# ▶ 예제 5D — 5교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex5d.py
from yecommon import *
dt = load("safetycam.detector")
frame = get_frame(VIDEOS["one_by_one"], 120)
for name in ["helmet_v0.3_640_fp16", "helmet_v0.3_640_int8"]:
    det = dt.Detector(E / f"{name}.engine", conf=0.35, classes=[0, 1, 2])
    det.detect(frame)                                                # warm-up
    t0 = time.perf_counter(); dets = det.detect(frame); ms = (time.perf_counter() - t0) * 1000
    kind = "NMS-free" if det.end2end else "one-to-many + NMS"
    print(f"{name:22s} imgsz {det.imgsz} · {kind:18s} · {ms:5.1f} ms →", [(d.name, round(d.conf, 2)) for d in sorted(dets, key=lambda d: -d.conf)])
