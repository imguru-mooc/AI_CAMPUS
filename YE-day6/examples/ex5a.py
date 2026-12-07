# ▶ 예제 5A — 5교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex5a.py
from yecommon import *
# ▶ 예제 5-A — on_sec · off_sec 바꾸기 (hallway_walk 의 head 조건)
rl = load("safetycam.rules"); tk = load("safetycam.tracker"); pp = load("safetycam.ppe")
tr, heads_per_frame = tk.Tracker(), []
for i in range(len(DETS["hallway_walk"]["frames"])):
    d = dets_at("hallway_walk", i); res = pp.assign_ppe(tr.update(d), d)
    heads_per_frame.append({k for k, (s, _) in res.items() if s == "head"})
rows = []
for on, off in [(0, 0), (0.5, 0.5), (1.0, 1.0), (2.0, 2.0), (1.0, 0)]:
    rule, ev = rl.DurationRule("no_helmet", on, off), []
    for i, h in enumerate(heads_per_frame):
        ev += rule.update(i / 10, h)
    ev += rule.close(len(heads_per_frame) / 10)
    st = [e for e in ev if e["kind"] == "start"]
    rows.append({"on_sec": on, "off_sec": off, "시작 수": len(st), "첫 시작 판정 (초)": st[0]["t"] if st else None,
                 "사건 (ID: 길이 초)": ", ".join(f"{e['key']}: {e['duration']}" for e in ev if e["kind"] == "end")})
display(pd.DataFrame(rows))
