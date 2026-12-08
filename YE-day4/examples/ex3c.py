# ▶ 예제 3C — 3교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex3c.py
from yecommon import *
rt = load("safetycam.trt_runtime")
model = rt.TRTModel(PROJ / "models" / "helmet_v0.3.engine")
frame = get_frame(VIDEOS["store_aisle"], 60)
blob = cv2.dnn.blobFromImage(frame, 1 / 255, (640, 640), swapRB=True)   # BGR→RGB · 0~1 · (1, 3, 640, 640)
out = model(blob)[0][0]                                                 # (300, 6)
order = np.argsort(-out[:, 4])                                          # 점수 높은 순서
names = ["person", "helmet", "head"]
print("입력", blob.shape, "→ 출력", out.shape)
print(" 순위   x1    y1    x2    y2   점수  클래스")
for r, i in enumerate(order[:8], 1):
    x1, y1, x2, y2, s, c = out[i]
    print(f"{r:4d} {x1:5.0f} {y1:5.0f} {x2:5.0f} {y2:5.0f}  {s:.2f}  {names[int(c)]}")
print("점수 0.35 넘는 줄:", int((out[:, 4] > 0.35).sum()), "/ 300")
