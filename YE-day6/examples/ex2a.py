# ▶ 예제 2A — 2교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex2a.py
from yecommon import *
# ▶ 예제 2-A — 설정 하나씩 바꾸기 (people_walk)
tk = load("safetycam.tracker")
def run_tracker(video, step=1, **kw):
    tr, ids, shown = tk.Tracker(**kw), set(), 0
    for i in range(0, len(DETS[video]["frames"]), step):
        vis = tr.update(dets_at(video, i)); ids |= {t.id for t in vis}; shown += len(vis)
    return len(ids), shown
cases = [("기본", {}), ("1단계만 (low = 0.35)", {"low": 0.35}), ("기다리지 않음 (buffer = 0)", {"buffer": 0}),
         ("중복 거르기 없음 (dup_iou = 1.01)", {"dup_iou": 1.01}), ("바로 확정 (min_hits = 1)", {"min_hits": 1})]
display(pd.DataFrame([{"설정": n, "ID 수": run_tracker("people_walk", **kw)[0], "보인 트랙 × 프레임": run_tracker("people_walk", **kw)[1]} for n, kw in cases]))
