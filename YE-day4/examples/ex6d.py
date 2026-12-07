# ▶ 예제 6D — 6교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex6d.py
from yecommon import *
out6 = PROJ / "outputs" / "v04_store_cam.mp4"
n6 = int(cv2.VideoCapture(str(out6)).get(cv2.CAP_PROP_FRAME_COUNT))          # 저장된 프레임 수
show([get_frame(out6, i) for i in (n6 // 10, n6 // 2)], [f"v0.4 (engine) — store_cam {n6 // 10}번째 저장 프레임", f"{n6 // 2}번째 저장 프레임"])
