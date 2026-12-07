# ✅ 직접 구현 3-1 확인 — python3 ye.py check 3
from yecommon import *
# ✅ 확인 — 정해진 작은 예 + store_aisle 전체
pp = load("safetycam.ppe"); tk = load("safetycam.tracker")
from safetycam.detector import Detection
T1 = tk.Track(1, (100, 100, 200, 400), 0.9); T2 = tk.Track(2, (300, 100, 400, 400), 0.9)
parts = [Detection((130, 90, 170, 130), 1, "helmet", 0.8), Detection((330, 100, 370, 140), 2, "head", 0.5),
         Detection((335, 105, 365, 135), 1, "helmet", 0.3), Detection((130, 300, 170, 340), 2, "head", 0.9)]
r = pp.assign_ppe([T1, T2], parts)
print({k: (v[0], v[1].conf if v[1] else None) for k, v in r.items()})
assert r[1][0] == "helmet" and r[2][0] == "head", "점수 0.3 helmet 은 기준 미만 · 무릎 높이의 head 는 머리 자리 밖"
assert pp.assign_ppe([tk.Track(3, (0, 0, 50, 100), 0.9)], parts)[3] == ("unknown", None)
from collections import Counter
tr, cnt = tk.Tracker(), Counter()
for i in range(len(DETS["store_aisle"]["frames"])):
    d = dets_at("store_aisle", i); tracks = tr.update(d)
    cnt.update(s for s, _ in pp.assign_ppe(tracks, d).values())
print("store_aisle 트랙-프레임 상태:", dict(cnt))
assert dict(cnt) == {"unknown": 107, "helmet": 95, "head": 130}, dict(cnt)
print("✅ safetycam/ppe.py (assign_ppe) 완성")
