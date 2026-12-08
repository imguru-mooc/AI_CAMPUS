# SafetyCam Edge — 영상 루프 · 실행 진입점 (v0.5: 성능 프로파일)
import contextlib
from pathlib import Path
import cv2
from .draw import draw_detections


class NullTimer:                         # 아무것도 재지 않는 타이머 (7교시에 진짜로 바꾼다)
    def __call__(self, name):
        return contextlib.nullcontext()


def run_video(source, out_path, detector, max_frames=None, timer=None):
    t = timer if timer is not None else NullTimer()
    cap = cv2.VideoCapture(str(source))
    fps = cap.get(cv2.CAP_PROP_FPS)
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))
    log, i = [], 0
    while max_frames is None or i < max_frames:
        with t("read"):
            ok, frame = cap.read()
        if not ok:
            break
        with t("detect"):
            dets = detector.detect(frame)                                          # ① detector 로 탐지
        with t("draw"):
            vis = draw_detections(frame, dets, info=f"frame {i}  people {len(dets)}")  # ② 그리기
        with t("write"):
            writer.write(vis)                                                      # ③ writer 로 저장
        log.append({"frame": i, "people": len(dets)})                              # ④ 기록
        i += 1
    cap.release(); writer.release()
    return log


# ── run_stream (v0.4 · 6교시) — 실시간 입력 루프 · 실행 진입점 ──
import argparse, time
import yaml
from .video_source import open_source
from .timer import StageTimer


def run_stream(src, detector, out_path=None, max_frames=None, timer=None, backend=""):
    """입력 객체(src) → 탐지 → 화면 글자(백엔드 · FPS · 버린 프레임) → (선택) 저장. 기록 목록을 돌려준다"""
    t = timer if timer is not None else NullTimer()
    writer, log, n = None, [], 0
    t0 = time.perf_counter()
    while max_frames is None or n < max_frames:
        # ① 한 프레임 읽기 (realtime 이면 여기서 기다리거나 건너뛴다)
        with t("read"):
            ok, frame = src.read()
        if not ok:
            break
        # ② 탐지
        with t("detect"):
            dets = detector.detect(frame)
        # ③ 지금까지의 FPS 와 버린 프레임을 화면에 적어 그리기
        n += 1
        fps = n / (time.perf_counter() - t0)
        with t("draw"):
            vis = draw_detections(frame, dets, info=f"{backend}  FPS {fps:.1f}  drop {src.dropped}")
        # ④ 저장 (out_path 가 있을 때만 — writer 는 첫 프레임 크기로 한 번 만든다)
        if out_path:
            if writer is None:
                Path(out_path).parent.mkdir(parents=True, exist_ok=True)
                h, w = vis.shape[:2]
                writer = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*"mp4v"), src.fps, (w, h))
            with t("write"):
                writer.write(vis)
        log.append({"frame": getattr(src, "index", n - 1), "people": len(dets), "fps": round(fps, 2), "dropped": src.dropped})
    if writer is not None:
        writer.release()
    return log


def detector_config(cfg, profile=None):
    """config 의 detector 칸 + (있으면) 프로파일 값을 덮어쓴 dict, 프로파일 이름"""
    det = dict(cfg["detector"])
    name = profile or cfg.get("profile")
    if name:
        det.update(cfg["profiles"][name])
    return det, name


def main(argv=None):
    """python3 -m safetycam.app --config config.yaml [--profile fast] [--max-frames N]  (저장소 폴더에서)"""
    from .detector import Detector
    ap = argparse.ArgumentParser(description="SafetyCam Edge")
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--profile", default=None, help="accurate · balanced · fast (비우면 config 의 profile)")
    ap.add_argument("--max-frames", type=int, default=None)
    args = ap.parse_args(argv)
    cfg = yaml.safe_load(open(args.config))
    det_cfg, prof = detector_config(cfg, args.profile)
    det = Detector(**det_cfg)
    src = open_source(cfg["source"])
    det.detect(src.read()[1])                                 # warm-up
    timer = StageTimer()
    out = cfg.get("output", {}).get("video")
    if out and prof:
        out = str(Path(out).with_name(f"{Path(out).stem}_{prof}{Path(out).suffix}"))
    label = f"{prof or '-'} {det_cfg.get('precision', 'fp32')} {det.imgsz}"
    log = run_stream(src, det, out, args.max_frames or cfg.get("output", {}).get("max_frames"), timer, backend=label)
    src.release()
    print(timer.summary().round(1).to_string())
    print(f"profile {prof} | frames {len(log)} | 실제 FPS {log[-1]['fps'] if log else 0} | 버린 프레임 {log[-1]['dropped'] if log else 0}")
    return log


if __name__ == "__main__":
    main()
# ── end run_stream ──
