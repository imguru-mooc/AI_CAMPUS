# ✅ 직접 구현 7-1 확인 — python3 ye.py check 7
from yecommon import *
# 진짜 빌드 대신 1초짜리 가짜 빌드로 규칙만 시험
ec = load("safetycam.engine_cache")
T7 = PROJ / "outputs" / "_cache_test"; shutil.rmtree(T7, ignore_errors=True); T7.mkdir(parents=True)
src7 = T7 / "m.onnx"; src7.write_bytes(b"graph")
calls = []
def fake_build(onnx_path, imgsz):                       # 1초 걸리는 척하고 가짜 엔진 파일을 만든다
    time.sleep(1); calls.append(imgsz)
    out = Path(onnx_path).with_suffix(".engine"); out.write_bytes(b"engine-%d" % imgsz); return out
steps = []
steps.append(("처음", ec.ensure_engine(T7 / "m_640.engine", src7, 640, build=fake_build)[1]))
steps.append(("두 번째", ec.ensure_engine(T7 / "m_640.engine", src7, 640, build=fake_build)[1]))
time.sleep(0.05); src7.write_bytes(b"new graph")      # 새로 학습해 ONNX 를 다시 만든 셈
steps.append((".onnx 새로 고침", ec.ensure_engine(T7 / "m_640.engine", src7, 640, build=fake_build)[1]))
steps.append(("imgsz 480 (같은 파일 이름)", ec.ensure_engine(T7 / "m_640.engine", src7, 480, build=fake_build)[1]))
for name, built in steps:
    print(f"{name:28s} → {'🔨 빌드' if built else '♻️ 캐시'}")
meta = json.loads((T7 / "m_640.json").read_text())
print("기록:", meta)
assert [b for _, b in steps] == [True, False, True, True], [b for _, b in steps]
assert calls == [640, 640, 480] and set(meta) >= {"source", "imgsz", "tensorrt", "build_sec"} and meta["build_sec"] >= 1
shutil.rmtree(T7)
print("✅ safetycam/engine_cache.py 완성")
