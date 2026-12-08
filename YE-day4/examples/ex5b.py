# ▶ 예제 5B — 5교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex5b.py
from yecommon import *
cfg_text = f"""\
# SafetyCam Edge v0.4 설정 — 경로는 저장소 (safetycam-edge) 기준
detector:
  model_path: models/helmet_v0.3.engine   # 3교시에 만든 엔진 (6교시에 TensorRT 탐지기로 실행)
  imgsz: 640
  conf: 0.35
  classes: [0, 1, 2]                   # person · helmet · head
source:
  path: {VIDEOS['store_cam']}          # 파일 · 폴더 · rtsp://… 중 하나
  realtime: true                       # 카메라처럼 원래 속도 (4교시)
  loop: false
output:
  video: outputs/v04_store_cam.mp4
  max_frames: 300
"""
(PROJ / "config.yaml").write_text(cfg_text)
cfg = yaml.safe_load(cfg_text)
vs = load("safetycam.video_source")
PLAY = DATA / "playlist"
for path in [cfg["source"]["path"], str(PLAY)]:
    s_ = vs.open_source({**cfg["source"], "path": path})
    ok, fr = s_.read(); s_.release()
    print(f"{type(s_).__name__:13s} {Path(path).name:20s} → {fr.shape[1]}×{fr.shape[0]} · {s_.fps:.0f} FPS")
print(open(PROJ / "config.yaml").read())
