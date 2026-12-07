# ▶ 예제 4A — 4교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex4a.py
from yecommon import *
vs = load("safetycam.video_source")
src = vs.VideoSource(VIDEOS["worker_cam"], realtime=True)
shots = []
for k in range(40):
    ok, frame = src.read()
    if k in (10, 11, 12, 13):
        shots.append((src.index, frame.copy()))
    time.sleep(0.08)
src.release()
print("쓰인 번호:", [i for i, _ in shots], "| 지금까지 건너뜀", src.dropped)
show([f for _, f in shots], [f"{i}번 프레임" for i, _ in shots], cols=4, size=4)
