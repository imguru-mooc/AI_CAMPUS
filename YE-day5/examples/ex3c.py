# ▶ 예제 3C — 3교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex3c.py
from yecommon import *
rt = load("safetycam.trt_runtime")
frame = get_frame(VIDEOS["store_aisle"], 60)
lb, r, px, py = load("safetycam.detector").letterbox(frame, 640)
x = np.ascontiguousarray(lb[:, :, ::-1].transpose(2, 0, 1)[None], dtype=np.float32) / 255.0
for name in ["helmet_v0.3_640_fp16", "helmet_v0.3_640_int8"]:
    out = rt.TRTModel(E / f"{name}.engine")(x)[0]
    if out.shape[-1] == 6:                                           # NMS-free (1, 300, 6)
        n = int((out[0, :, 4] >= 0.35).sum())
    else:                                                            # one-to-many (1, 7, 8400) — 칸마다 점수 3개 중 가장 큰 것
        n = int((out[0, 4:].max(0) >= 0.35).sum())
    print(f"{name}: 출력 {out.shape} · 점수 0.35 넘는 후보 {n}개")
o = rt.TRTModel(E / "helmet_v0.3_640_int8.engine")(x)[0][0]          # (7, 8400)
top = o[4:].max(0).argsort()[::-1][:5]
print("INT8 점수 높은 5칸 [cx, cy, w, h, person, helmet, head]:")
print(np.round(o[:, top].T, 2))
