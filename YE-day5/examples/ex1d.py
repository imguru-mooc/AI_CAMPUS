# ▶ 예제 1D — 1교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex1d.py
from yecommon import *
det = load("safetycam.detector").Detector(E / "helmet_v0.3_640_fp16.engine", conf=0.35, classes=[0, 1, 2])
draw = load("safetycam.draw")
frame = get_frame(VIDEOS["worker_zone"], 100)
det.detect(frame)                                                   # warm-up
t0 = time.perf_counter(); dets = det.detect(frame); ms = (time.perf_counter() - t0) * 1000
for d in sorted(dets, key=lambda d: -d.conf):
    print(f"{d.name:7s} {d.conf:.2f}  {tuple(round(v) for v in d.xyxy)}")
print(f"탐지 {len(dets)}개 · detect {ms:.1f} ms (전처리 · 엔진 · 후처리)")
show(draw.draw_detections(frame, dets, "FP16 engine"), ["worker_zone 100 — FP16 엔진"], cols=1, size=8)
