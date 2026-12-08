# ✅ 직접 구현 1-1 확인 — python3 ye.py check 1
from yecommon import *
# 1교시 — v0.3 모델의 두 번째 Conv 층 하나짜리 ONNX 로 빠르게 시험 (보드에서만)
be, rt = load("tools.build_engine"), load("safetycam.trt_runtime")
ONNX1 = DAYDIR / "data" / "tiny_conv1.onnx"
ref = np.load(DAYDIR / "data" / "tiny_conv1_ref.npz")                 # 개발 PC (ONNX Runtime) 의 입력 · 출력
tmp = OUT / "_check1"
for prec, tol in [("fp32", 1e-3), ("fp16", 3e-2)]:
    t0 = time.perf_counter()
    p = be.build_engine(ONNX1, tmp / f"tiny_{prec}.engine", prec, 0.25)
    assert p is not None and Path(p) == tmp / f"tiny_{prec}.engine", "④ 저장한 엔진 경로 (Path) 를 돌려줘야 합니다"
    assert Path(p).exists() and Path(p).stat().st_size > 1000, "④ 엔진 바이트를 파일에 썼나요?"
    y = rt.TRTModel(p)(ref["x"])[0]
    err = float(np.abs(y - ref["y"]).max())
    print(f"{prec}: 빌드 {time.perf_counter() - t0:.1f}초 · 출력 {y.shape} · ONNX Runtime 과 최대 차이 {err:.5f}")
    assert y.shape == (1, 32, 40, 40) and err < tol, f"{prec} 결과가 ONNX 와 너무 다릅니다 ({err:.4f}) — ③ 정밀도 플래그를 확인"
bad = tmp / "bad.onnx"; bad.write_bytes(b"this is not onnx")
try:
    be.build_engine(bad, tmp / "bad.engine", "fp32", 0.25)
    raise AssertionError("ONNX 가 아닌 파일이면 RuntimeError 여야 합니다 — ① parse 결과 확인")
except RuntimeError as e:
    print("기대한 오류:", str(e)[:70])
try:
    be.build_engine(ONNX1, tmp / "x.engine", "int8")
    raise AssertionError("보정기 없는 INT8 은 ValueError 여야 합니다")
except ValueError:
    pass
shutil.rmtree(tmp, ignore_errors=True)
print("✅ tools/build_engine.py (build_engine) 완성")
