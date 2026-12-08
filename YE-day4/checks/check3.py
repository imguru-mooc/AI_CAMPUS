# ✅ 직접 구현 3-1 확인 — python3 ye.py check 3
from yecommon import *
# 예제 3-A 의 엔진으로 시험 (보드에서만)
ENG = PROJ / "models" / "helmet_v0.3.engine"
if not ENG.exists():
    sys.exit("❌ models/helmet_v0.3.engine 이 없습니다 — 예제 3-A (trtexec) 로 엔진부터 만드세요")
rt = load("safetycam.trt_runtime")
model = rt.TRTModel(ENG)
x0 = np.zeros(model.inputs[0]["shape"], np.float32)
outs = model(x0)
assert isinstance(outs, list) and len(outs) == 1, "출력 배열의 목록 (출력 1개) 을 돌려줘야 합니다 — ④ return"
assert outs[0].shape == (1, 300, 6), f"출력 모양이 (1, 300, 6) 이어야 합니다 — 지금 {outs[0].shape}"
pics = sorted((PROJ / "deploy" / "calib").glob("ultralytics-ppe-nov2026-002.jpg")) or sorted((PROJ / "deploy" / "calib").glob("*.jpg"))
img = cv2.imread(str(pics[0]))
blob = cv2.dnn.blobFromImage(img, 1 / 255, (640, 640), swapRB=True)     # 간단 전처리 (6교시에 제대로)
a, b = model(blob)[0], model(blob)[0]
print(f"사진 {pics[0].name} → 가장 높은 점수 {a[0, :, 4].max():.2f}")
assert a[0, :, 4].max() > 0.5, "사람 사진인데 점수가 낮습니다 — ① 복사 (받는 곳, 보내는 곳 순서 · H2D) 와 ④ 기다리기를 확인"
assert np.allclose(a, b, atol=1e-4), "같은 입력이면 같은 출력이어야 합니다"
assert not np.shares_memory(a, model.outputs[0]["host"]), "출력 버퍼를 그대로 돌려주면 다음 추론이 덮어씁니다 — .copy()"
print("✅ safetycam/trt_runtime.py (TRTModel) 완성")
