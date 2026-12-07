# ▶ 예제 7C — 7교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex7c.py
from yecommon import *
app = load("safetycam.app")
c7 = {"detector": {"model_path": "models/a.engine", "imgsz": 640, "conf": 0.35}, "profile": "balanced",
      "profiles": {"balanced": {"model_path": "models/b.engine", "precision": "fp16", "imgsz": 480}, "fast": {"model_path": "models/c.engine", "precision": "int8", "imgsz": 640}}}
print(app.detector_config(c7))
print(app.detector_config(c7, "fast"))
assert app.detector_config(c7)[0]["model_path"] == "models/b.engine" and app.detector_config(c7, "fast")[0]["precision"] == "int8"
assert app.detector_config({"detector": {"model_path": "x.engine"}})[1] is None
print("✅ 프로파일 값이 detector 칸을 덮어쓴다 (conf 처럼 프로파일에 없는 값은 그대로)")
