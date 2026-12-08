# ▶ 예제 7A — 7교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex7a.py
from yecommon import *
dm = load("safetycam.detector")
for k in range(2):
    t0 = time.perf_counter()
    det = dm.Detector(PROJ / "models" / "helmet_v0.3_640.engine", conf=0.35, classes=[0, 1, 2], source_onnx=PROJ / "deploy" / "helmet_v0.3.onnx")
    print(f"{k + 1}번째 준비 {time.perf_counter() - t0:.1f} 초")
print("기록:", json.loads((PROJ / "models" / "helmet_v0.3_640.json").read_text()))
