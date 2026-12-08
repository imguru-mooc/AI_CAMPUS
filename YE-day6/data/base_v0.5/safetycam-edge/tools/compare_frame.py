# 같은 프레임을 여러 엔진으로 탐지해 그림을 나란히 저장 (v0.5)
#   cd ~/work/safetycam-edge && python3 -m tools.compare_frame <영상> <프레임 번호> <출력 jpg> <엔진1> <엔진2> …
import sys
from pathlib import Path
import cv2
import numpy as np
from safetycam.detector import Detector
from safetycam.draw import draw_detections

video, idx, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
cap = cv2.VideoCapture(video); cap.set(cv2.CAP_PROP_POS_FRAMES, idx); ok, frame = cap.read(); cap.release()
tiles = []
for eng in sys.argv[4:]:
    det = Detector(eng, conf=0.35, classes=[0, 1, 2])
    det.imgsz = int(det.model.inputs[0]["shape"][-1])
    dets = det.detect(frame)
    name = Path(eng).stem
    print(f"{name:28s}", [(d.name, round(d.conf, 3)) for d in sorted(dets, key=lambda d: -d.conf)])
    tiles.append(draw_detections(frame, dets, name))
Path(out).parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(out, np.hstack(tiles))
print("🖼", out)
