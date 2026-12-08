# 한 엔진의 제품 안 detect 시간 (letterbox · 전처리 · 복사 · 엔진 · 후처리 · Python 포함)
#   cd ~/work/safetycam-edge && python3 -m tools.detect_ms <엔진> <영상>
import sys, time
import numpy as np
from safetycam.detector import Detector
from safetycam.video_source import VideoSource

eng, video = sys.argv[1], sys.argv[2]
det = Detector(eng, conf=0.35, classes=[0, 1, 2])
det.imgsz = int(det.model.inputs[0]["shape"][-1])
src = VideoSource(video, loop=True)
det.detect(src.read()[1])                                        # warm-up
ms = []
for _ in range(150):
    ok, f = src.read()
    t0 = time.perf_counter(); det.detect(f); ms.append((time.perf_counter() - t0) * 1000)
src.release()
print(f"detect_ms mean {np.mean(ms):.2f} · p95 {np.percentile(ms, 95):.2f} ({len(ms)}장)")
