# ▶ 예제 7C — 7교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex7c.py
from yecommon import *
cfg_text = f"""\
# SafetyCam Edge v0.4 설정 — Jetson · TensorRT 엔진 (경로는 저장소 기준)
detector:
  model_path: models/helmet_v0.3_640.engine   # 없거나 낡았으면 source_onnx 로 자동 빌드 (engine_cache)
  source_onnx: deploy/helmet_v0.3.onnx
  imgsz: 640
  conf: 0.35
  classes: [0, 1, 2]                          # person · helmet · head
source:
  path: {VIDEOS['store_cam']}                 # 파일 · 폴더 · rtsp://… 중 하나
  realtime: true
  loop: false
output:
  video: outputs/v04_engine_store_cam.mp4
  max_frames: 300
"""
(PROJ / "config.yaml").write_text(cfg_text)
cfg = yaml.safe_load(cfg_text)
assert cfg["detector"]["model_path"].endswith(".engine") and cfg["source"]["realtime"] is True
print(cfg_text)
