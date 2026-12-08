# SafetyCam Edge — 벤치마크 원칙: warm-up · 반복 · mean · p50 · p95, 모델만 vs 전체 파이프라인 (v0.5)
#   cd ~/work/safetycam-edge && python3 -m tools.bench <영상> <엔진1> <엔진2> …
import datetime, json, subprocess, sys, time
from pathlib import Path
import numpy as np
import pandas as pd


def summarize(ms):
    """ms 목록 → {"n", "mean_ms", "p50_ms", "p95_ms", "fps"} (fps = 1000 ÷ mean)"""
    # ① 배열로
    a = np.asarray(ms, dtype=float)
    # ② 평균 · 중앙값 · 95 백분위
    mean, p50, p95 = a.mean(), np.percentile(a, 50), np.percentile(a, 95)
    # ③ ④ 반올림해 dict 로 (fps 는 평균 기준)
    return {"n": int(a.size), "mean_ms": round(float(mean), 2), "p50_ms": round(float(p50), 2),
            "p95_ms": round(float(p95), 2), "fps": round(1000.0 / float(mean), 1)}


def bench_model(det, frames, warmup=10, repeat=100):
    """미리 읽어 둔 프레임으로 detect 만 — 디코딩 · 그리기 · 저장 없음"""
    for i in range(warmup):
        det.detect(frames[i % len(frames)])
    ms = []
    for i in range(repeat):
        t0 = time.perf_counter(); det.detect(frames[i % len(frames)]); ms.append((time.perf_counter() - t0) * 1000)
    return summarize(ms)


def bench_pipeline(det, video, n=150, warmup=10):
    """파일 모드로 읽기 → 탐지 → 그리기 한 바퀴 전체 (저장 없음)"""
    from safetycam.video_source import VideoSource
    from safetycam.draw import draw_detections
    src = VideoSource(video, loop=True)
    for _ in range(warmup):
        det.detect(src.read()[1])
    ms = []
    for _ in range(n):
        t0 = time.perf_counter()
        ok, frame = src.read()
        draw_detections(frame, det.detect(frame), "")
        ms.append((time.perf_counter() - t0) * 1000)
    src.release()
    return summarize(ms)


def power_mode():
    try:
        q = subprocess.run(["nvpmodel", "-q"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        q = ""
    return q.splitlines()[0].split(":")[1].strip() if "Power Mode" in q else "unknown"


if __name__ == "__main__":
    from safetycam.detector import Detector
    from safetycam.video_source import VideoSource
    video, engines, mode = sys.argv[1], sys.argv[2:], power_mode()
    src = VideoSource(video); frames = [src.read()[1] for _ in range(30)]; src.release()
    rows = []
    for eng in engines:
        meta = json.loads(Path(eng).with_suffix(".json").read_text()) if Path(eng).with_suffix(".json").exists() else {}
        det = Detector(eng, conf=0.35, classes=[0, 1, 2])
        for kind, res in [("model", bench_model(det, frames)), ("pipeline", bench_pipeline(det, video))]:
            rows.append({"date": datetime.date.today().isoformat(), "platform": f"Jetson Orin Nano Super {mode}", "model": "helmet_v0.3",
                         "format": "engine", "engine": Path(eng).name, "precision": meta.get("precision", "fp32"), "imgsz": det.imgsz, "kind": kind, **res})
            print(rows[-1])
    new = pd.DataFrame(rows)
    new.to_csv("docs/bench_v05.csv", index=False)
    old = pd.read_csv("deploy/bench.csv")                    # Day 3 · 4 의 열 + 정밀도 · 측정 종류
    add = new.rename(columns={"mean_ms": "detect_ms", "p95_ms": "detect_p95_ms"})
    cols = list(old.columns) + [c for c in ["precision", "kind"] if c not in old.columns]
    pd.concat([old, add], ignore_index=True).reindex(columns=cols).to_csv("deploy/bench.csv", index=False)
    print(new[["engine", "precision", "imgsz", "kind", "mean_ms", "p95_ms", "fps"]].to_string(index=False))
    print("→ docs/bench_v05.csv · deploy/bench.csv 에 행 추가")
