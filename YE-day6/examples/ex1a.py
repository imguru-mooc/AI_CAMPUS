# ▶ 예제 1A — 1교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex1a.py
from yecommon import *
# ▶ 예제 1-A — 이웃 프레임의 사람 상자 IoU (미리 저장한 실제 탐지)
def iou1(a, b):                                       # 상자 두 개 → IoU (Day 1 과 같은 식)
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter)

rows = []
for i in range(100, 106):
    a = [d for d in dets_at("one_by_one", i, 0.35) if d.cls == 0][0]
    b = [d for d in dets_at("one_by_one", i + 1, 0.35) if d.cls == 0][0]
    rows.append({"프레임": f"{i} → {i + 1}", "앞 상자": tuple(round(v) for v in a.xyxy), "뒤 상자": tuple(round(v) for v in b.xyxy), "IoU": round(iou1(a.xyxy, b.xyxy), 3)})
display(pd.DataFrame(rows))
print("→ 같은 사람의 이웃 프레임 IoU 는 1 에 가깝다 (서 있는 사람 · 10 FPS)")
