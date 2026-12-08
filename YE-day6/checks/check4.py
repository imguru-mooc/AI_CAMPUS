# ✅ 직접 구현 4-1 확인 — python3 ye.py check 4
from yecommon import *
# ✅ 확인 — 정해진 예 + worker_zone 전체
zn = load("safetycam.zones"); tk = load("safetycam.tracker")
W, H = DETS["worker_zone"]["wh"]                                    # worker_zone 768 × 432
sq = zn.Zone("sq", [[0.1, 0.1], [0.5, 0.1], [0.5, 0.5], [0.1, 0.5]], 100, 100)
print(sq.name, sq.poly.tolist(), [sq.contains(p) for p in [(30, 30), (50, 30), (60, 30), (np.float64(10.0), np.float32(50.0))]])
assert sq.poly.dtype == np.float32 and [sq.contains(p) for p in [(30, 30), (50, 30), (60, 30)]] == [True, True, False]
assert zn.load_zones(None, 10, 10) == [] and len(zn.load_zones([{"name": "a", "points": ZONE_W}], W, H)) == 1
z = zn.load_zones([{"name": "loading", "points": ZONE_W}], W, H)[0]
tr, hits = tk.Tracker(), []
for i in range(len(DETS["worker_zone"]["frames"])):
    hits += [(t.id, i) for t in tr.update(dets_at("worker_zone", i)) if z.contains(t.foot)]
print("발이 구역 안인 트랙-프레임:", len(hits), "· ID", sorted({h[0] for h in hits}), "· 프레임", hits[0][1], "~", hits[-1][1])
assert len(hits) == 28 and {h[0] for h in hits} == {1}
print("✅ safetycam/zones.py (Zone · load_zones) 완성")
