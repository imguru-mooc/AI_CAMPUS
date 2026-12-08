# ✅ 직접 구현 5-1 확인 — python3 ye.py check 5
from yecommon import *
# ✅ 확인 — 정해진 짧은 예 + hallway_walk
rl = load("safetycam.rules")
r = rl.DurationRule("x", on_sec=0.3, off_sec=0.2)
seq = [{1}, {1}, {1}, {1}, set(), {1}, set(), set(), set(), set()]           # 0.1초 간격
ev = [(round(i / 10, 1), e["kind"], e["key"], e["duration"]) for i, s in enumerate(seq) for e in r.update(i / 10, s)]
print("짧은 예:", ev)
assert ev == [(0.3, "start", 1, 0.0), (0.8, "end", 1, 0.6)], "0.4초의 한 장 끊김은 같은 사건 · 끝 = 0.6초에 처음 사라짐 → 0.8초에 확정"
assert r.active() == set()
tk = load("safetycam.tracker"); pp = load("safetycam.ppe")
tr, rule, events, n_rise, prev = tk.Tracker(), rl.DurationRule("no_helmet", 1.0, 1.0), [], 0, set()
for i in range(len(DETS["hallway_walk"]["frames"])):
    d = dets_at("hallway_walk", i); res = pp.assign_ppe(tr.update(d), d)
    heads = {k for k, (s, _) in res.items() if s == "head"}
    n_rise += len(heads - prev); prev = heads
    events += rule.update(i / 10, heads)
events += rule.close(26.0)
print(f"프레임마다 세면 {n_rise}번 → 규칙:", [(e["kind"], e["key"], round(e["t"], 1), e["duration"]) for e in events])
assert n_rise == 25 and [(e["kind"], e["key"]) for e in events] == [("start", 4), ("end", 4), ("start", 7), ("end", 7)]
assert events[1]["duration"] == 2.4
print("✅ safetycam/rules.py (DurationRule.update) 완성")
