# ▶ 예제 6A — 6교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex6a.py
from yecommon import *
dm = load("safetycam.detector"); dr = load("safetycam.draw")
det = dm.Detector(PROJ / "models" / "helmet_v0.3.engine", conf=0.35, classes=[0, 1, 2])
frame = get_frame(VIDEOS["store_cam"], 90)
x, (r, px, py) = det.preprocess(frame)
print(f"전처리: {frame.shape} → {x.shape} {x.dtype} · 값 {x.min():.2f} ~ {x.max():.2f} · 배율 r = {r} · 여백 px = {px}, py = {py}")
dets = det.detect(frame)
print(f"탐지 {len(dets)}개 (backend = {det.backend})")
for d_ in dets[:8]:
    print(f"  {d_.name:7s} {d_.conf:.2f}  {[round(v) for v in d_.xyxy]}")
show([dm.letterbox(frame)[0], dr.draw_detections(frame, dets, info=f"{det.backend}  {len(dets)} dets")],
     ["전처리 (letterbox 640 × 640)", "후처리 → 원본 좌표로 그린 결과"])
