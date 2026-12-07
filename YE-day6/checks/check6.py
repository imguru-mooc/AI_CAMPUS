# ✅ 직접 구현 6-1 확인 — python3 ye.py check 6
from yecommon import *
# ✅ 확인 — 작은 예 + worker_cam 전체 (추적 → 구역 → 규칙 → 기록 · 경보)
el = load("safetycam.event_log"); tk = load("safetycam.tracker"); zn = load("safetycam.zones"); rl = load("safetycam.rules")
lg = el.EventLog(POUT / "t6.csv", POUT / "t6")
p = lg.log({"kind": "start", "rule": "zone:a", "key": 9, "t": 1.234, "duration": 0.0}, np.zeros((10, 10, 3), np.uint8))
q = lg.log({"kind": "end", "rule": "zone:a", "key": 9, "t": 3.0, "duration": 1.77})
assert p.endswith("evt_0001_zone-a_id9.jpg") and Path(p).exists() and q == "" and lg.n == 1
assert open(POUT / "t6.csv").read().splitlines()[1:] == [f"1.23,start,zone:a,9,0.0,{p}", "3.0,end,zone:a,9,1.77,"]

cap = cv2.VideoCapture(str(VIDEOS["worker_cam"])); W6, H6 = DETS["worker_cam"]["wh"]; fps6 = DETS["worker_cam"]["fps"]
zone = zn.Zone("loading", ZONE_W, W6, H6)
tr, rule, alarm = tk.Tracker(), rl.DurationRule("zone:loading", 0.5, 1.0), el.Alarm(10.0)
log6 = el.EventLog(POUT / "events_worker_cam.csv", POUT / "events_worker_cam")
rings = []
for i in range(len(DETS["worker_cam"]["frames"])):
    ok, frame = cap.read()
    tracks = tr.update(dets_at("worker_cam", i))
    for ev in rule.update(i / fps6, {t.id for t in tracks if zone.contains(t.foot)}):
        vis = frame.copy()
        for t in tracks:
            cv2.rectangle(vis, tuple(map(int, t.box[:2])), tuple(map(int, t.box[2:])), (0, 0, 255) if t.id == ev["key"] else (0, 200, 0), 3)
            cv2.putText(vis, f"ID {t.id}", (int(t.box[0]), int(t.box[1]) - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        cv2.polylines(vis, [zone.poly.astype(int).reshape(-1, 1, 2)], True, (0, 0, 255), 3)
        log6.log(ev, vis)
        if alarm.should_ring(ev):
            rings.append(round(ev["t"], 2))
cap.release()
ev6 = pd.read_csv(POUT / "events_worker_cam.csv")
display(ev6)
print("경보가 울린 시각:", rings)
assert list(ev6["kind"]) == ["start", "start", "end", "end"] and list(ev6["track_id"]) == [3, 4, 3, 4] and log6.n == 2 and rings == [10.13]
show([cv2.imread(s) for s in ev6["snapshot"].dropna()], [Path(s).name for s in ev6["snapshot"].dropna()], cols=2, size=7)
print("✅ safetycam/event_log.py (EventLog.log) 완성")
