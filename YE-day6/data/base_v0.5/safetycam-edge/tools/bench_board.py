# 보드의 엔진 탐지기를 Day 3 bench 와 같은 조건으로 재서 deploy/bench.csv 에 한 줄을 붙인다
#   cd ~/work/safetycam-edge && python3 -m tools.bench_board
import datetime, subprocess
from pathlib import Path
import pandas as pd
from safetycam.detector import Detector
from safetycam.video_source import VideoSource
from safetycam.timer import StageTimer
from safetycam.app import run_stream

VID = Path.home() / "safetycam-data" / "videos"
try:
    q = subprocess.run(["nvpmodel", "-q"], capture_output=True, text=True).stdout
except FileNotFoundError:
    q = ""
MODE = q.splitlines()[0].split(":")[1].strip() if "Power Mode" in q else "unknown"      # 전원 모드도 함께 적는다
det = Detector("models/helmet_v0.3_640.engine", conf=0.35, classes=[0, 1, 2], imgsz=640, source_onnx="deploy/helmet_v0.3.onnx")
src = VideoSource(VID / "worker_zone.mp4")                     # 파일 모드 — Day 3 bench 와 같은 조건
det.detect(src.read()[1])                                      # warm-up
tm = StageTimer()
run_stream(src, det, None, 150, tm, backend=det.backend); src.release()
s = tm.summary()
rt = VideoSource(VID / "store_cam.mp4", realtime=True)         # 실시간 — 30 FPS 카메라 흉내
log = run_stream(rt, det, None, 300, None, backend=det.backend); rt.release()
row = {"date": datetime.date.today().isoformat(), "platform": f"Jetson Orin Nano Super {MODE}", "model": "helmet_v0.3",
       "format": "engine", "imgsz": 640, "detect_ms": round(float(s.loc["detect", "mean_ms"]), 1), "detect_p95_ms": round(float(s.loc["detect", "p95_ms"]), 1),
       "fps": round(tm.fps(), 1), "rt_fps": log[-1]["fps"], "rt_drop": log[-1]["dropped"]}
print(row)
bench = pd.concat([pd.read_csv("deploy/bench.csv"), pd.DataFrame([row])], ignore_index=True)
bench.to_csv("deploy/bench.csv", index=False)
print(bench.to_string())
