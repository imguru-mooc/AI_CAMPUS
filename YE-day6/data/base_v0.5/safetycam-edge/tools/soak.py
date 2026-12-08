# 정해진 시간 동안 탐지만 계속 돌리며 1초마다 FPS 를 CSV 로 남긴다 (tegrastats 기록과 절대 시각으로 맞춤)
#   cd ~/work/safetycam-edge && python3 -m tools.soak --engine models/helmet_v0.3_640_fp16.engine --seconds 30 --out outputs/soak.csv
import argparse, csv, time
from pathlib import Path
from safetycam.detector import Detector
from safetycam.video_source import VideoSource

ap = argparse.ArgumentParser()
ap.add_argument("--engine", required=True)
ap.add_argument("--video", default=str(Path.home() / "safetycam-data" / "videos" / "worker_cam.mp4"))
ap.add_argument("--seconds", type=float, default=30)
ap.add_argument("--out", default="outputs/soak.csv")
a = ap.parse_args()
det = Detector(a.engine, conf=0.35, classes=[0, 1, 2])
src = VideoSource(a.video, loop=True)                       # 파일 모드 + 반복 — 쉬지 않고 계속 일한다
det.detect(src.read()[1])                                   # warm-up
rows, n, t_end, t_sec = [], 0, time.time() + a.seconds, time.time()
while time.time() < t_end:
    det.detect(src.read()[1]); n += 1
    if time.time() - t_sec >= 1.0:
        rows.append({"time": round(time.time(), 2), "fps": round(n / (time.time() - t_sec), 2)}); n, t_sec = 0, time.time()
src.release()
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
with open(a.out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["time", "fps"]); w.writeheader(); w.writerows(rows)
print(f"{len(rows)}초 · 평균 FPS {sum(r['fps'] for r in rows) / max(1, len(rows)):.1f} → {a.out}")
