# ✅ 직접 구현 7-1 확인 — python3 ye.py check 7
from yecommon import *
# ✅ 확인 — store_cam 전체를 config v0.6 값으로
pl = load("safetycam.pipeline")
ZONE_S = [[0.30, 0.62], [0.60, 0.62], [0.62, 0.99], [0.25, 0.99]]
CFG6 = {"tracker": {"high": 0.35, "low": 0.10, "iou_thr": 0.2, "buffer": 30, "min_hits": 2},
        "ppe": {"part_conf": 0.35, "top": 0.10, "bottom": 0.35}, "zones": [{"name": "display", "points": ZONE_S}],
        "rules": {"no_helmet": {"on_sec": 1.0, "off_sec": 1.0}, "zone": {"on_sec": 0.5, "off_sec": 1.0}}}
pipe = pl.SafetyPipeline(CFG6, *DETS["store_cam"]["wh"])
print("규칙:", list(pipe.rules))
evs = []
for i in range(len(DETS["store_cam"]["frames"])):
    tracks, ppe, ev = pipe.step(dets_at("store_cam", i), i / 30)
    evs += ev
starts = [(e["rule"], e["key"], round(e["t"], 2)) for e in evs if e["kind"] == "start"]
print("시작 사건:", starts)
assert starts == [("no_helmet", 2, 3.6), ("zone:display", 1, 4.2), ("no_helmet", 2, 12.27), ("zone:display", 2, 16.37), ("zone:display", 4, 19.83)], starts
assert set(pipe.active()) == {"no_helmet", "zone:display"} and len(pipe.close(20.03)) == 3
print("✅ safetycam/pipeline.py (SafetyPipeline.step) 완성")
