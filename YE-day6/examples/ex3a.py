# ▶ 예제 3A — 3교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex3a.py
from yecommon import *
# ▶ 예제 3-A — bottom (머리 자리 아래 끝) 바꾸기 · 트랙별 상태
from collections import Counter
pp = load("safetycam.ppe"); tk = load("safetycam.tracker")
rows = []
for bottom in [0.2, 0.35, 0.6]:
    tr, per = tk.Tracker(), {}
    for i in range(len(DETS["store_aisle"]["frames"])):
        d = dets_at("store_aisle", i)
        for tid, (st, _) in pp.assign_ppe(tr.update(d), d, bottom=bottom).items():
            per.setdefault(tid, Counter())[st] += 1
    for tid, c in sorted(per.items()):
        rows.append({"bottom": bottom, "ID": tid, **{k: c.get(k, 0) for k in ["helmet", "head", "unknown"]}})
display(pd.DataFrame(rows).pivot(index="ID", columns="bottom", values=["helmet", "head", "unknown"]))
