# 같은 사진을 6번 탐지하며 장마다 걸린 시간을 잰다 — 첫 장만 느린가?
#   cd ~/work/safetycam-edge && python3 -m tools.warmup_demo
import time, cv2
from pathlib import Path
from safetycam.detector import Detector

det = Detector("models/helmet_v0.3.engine", conf=0.35, classes=[0, 1, 2])
frame = cv2.imread(str(sorted(Path("deploy/calib").glob("*.jpg"))[0]))
ms = []
for _ in range(6):
    t0 = time.perf_counter()
    det.detect(frame)
    ms.append(round((time.perf_counter() - t0) * 1000, 1))
print("탐지 ms:", ms)
print(f"첫 장 {ms[0]} ms · 나머지 평균 {sum(ms[1:]) / 5:.1f} ms")
