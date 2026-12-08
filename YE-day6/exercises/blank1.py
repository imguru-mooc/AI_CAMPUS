# ✏️ 빈칸 채우기 1 — 두 상자의 IoU 직접 계산하기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank1.py
from yecommon import *
check_blanks(__file__)
a = [d for d in dets_at("one_by_one", 100, 0.35) if d.cls == 0][0].xyxy
b = [d for d in dets_at("one_by_one", 101, 0.35) if d.cls == 0][0].xyxy
ix1, iy1 = ____(a[0], b[0]), max(a[1], b[1])               # ① 겹친 사각형의 왼쪽 위 = 큰 쪽
ix2, iy2 = ____(a[2], b[2]), min(a[3], b[3])               # ② 오른쪽 아래 = 작은 쪽
inter = max(0, ix2 - ix1) * max(0, iy2 - iy1)
area_a = (a[2] - a[0]) * (a[3] - a[1]); area_b = (b[2] - b[0]) * (b[3] - b[1])
iou = inter / (area_a + area_b - ____)                     # ③ 합집합 = 두 넓이 − 겹친 넓이
print(f"겹친 넓이 {inter:.0f} · 합집합 {area_a + area_b - inter:.0f} → IoU {iou:.3f}")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인 — 예제 1-A 의 iou1 과 비교
def iou1(a, b):                                       # 상자 두 개 → IoU (예제 1-A 와 같은 식)
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter)
assert abs(iou - iou1(a, b)) < 1e-9 and 0.99 < iou <= 1.0, iou
print("✅ 통과 — 이웃 프레임의 같은 사람: IoU", round(iou, 3))
print('💡 정리: 겹친 사각형 = (큰 x1 · 큰 y1) ~ (작은 x2 · 작은 y2), 합집합에서 겹친 넓이를 한 번 뺀다. 같은 사람의 이웃 프레임은 IoU ≈ 1.')
