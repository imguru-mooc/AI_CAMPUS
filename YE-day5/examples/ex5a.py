# ▶ 예제 5A — 5교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex5a.py
from yecommon import *
e2e, o2m = RAWOUT["e2e"], RAWOUT["o2m"]
print("NMS-free  (FP32 · FP16 엔진):", e2e.shape, "→ 후보 300개 × [x1, y1, x2, y2, score, cls]")
print(np.round(e2e[0, :5], 2))
print("\none-to-many (INT8 엔진):", o2m.shape, "→ 8400개 위치 × [cx, cy, w, h, person, helmet, head] (모양을 돌려 봐야 함)")
print(np.round(o2m[0].T[o2m[0][4:].max(0).argsort()[-3:][::-1]], 2))
print("\n점수 0.35 이상 — NMS-free:", int((e2e[0, :, 4] >= 0.35).sum()), "개 | one-to-many:", int((o2m[0][4:].max(0) >= 0.35).sum()), "개 (같은 물체에 겹친 후보가 많다 → NMS 필요)")
