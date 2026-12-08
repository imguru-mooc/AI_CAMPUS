# ✏️ 빈칸 채우기 1 — 엔진 이름 · ONNX 고르기 · workspace 바이트
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank1.py
from yecommon import *
check_blanks(__file__)
def engine_name(imgsz, precision):
    return f"helmet_v0.3_{____}_{precision}.engine"           # ① 이름에 입력 크기

def which_onnx(imgsz, precision):
    kind = "o2m" if precision == "____" else "e2e"           # ② one-to-many 를 쓰는 정밀도
    return {(640, "e2e"): "helmet_v0.3.onnx", (480, "e2e"): "helmet_v0.3_480.onnx", (640, "o2m"): "helmet_v0.3_o2m.onnx"}[(imgsz, kind)]

ws_bytes = int(2 * (1 << ____))                               # ③ 2 GiB → 바이트
for sz, p in [(640, "fp32"), (640, "fp16"), (640, "int8"), (480, "fp16")]:
    print(f"{which_onnx(sz, p):22s} → {engine_name(sz, p)}")
print("workspace 2 GiB =", f"{ws_bytes:,}", "바이트")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert engine_name(640, "fp16") == "helmet_v0.3_640_fp16.engine" and engine_name(480, "fp16") == "helmet_v0.3_480_fp16.engine"
assert which_onnx(640, "int8") == "helmet_v0.3_o2m.onnx" and which_onnx(640, "fp32") == "helmet_v0.3.onnx"
assert ws_bytes == 2147483648, "2 GiB = 2 × 2³⁰ 바이트"
print("✅ 통과")
print('💡 정리: 엔진 이름 = 모델_크기_정밀도. 입력 크기 · 출력 방식은 ONNX 가 정하므로 INT8 은 one-to-many ONNX 에서. workspace 는 바이트로 (GiB × 2³⁰).')
