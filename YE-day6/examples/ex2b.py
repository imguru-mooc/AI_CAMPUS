# ▶ 예제 2B — 2교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex2b.py
from yecommon import *
# ▶ 예제 2-B — 건너뛰기 (= 낮은 FPS) 와 이웃 IoU
tk = load("safetycam.tracker")
rows = []
for step in [1, 2, 4, 8]:
    tr, prev, ious, ids = tk.Tracker(), {}, [], set()
    for i in range(0, len(DETS["people_walk"]["frames"]), step):
        for t in tr.update(dets_at("people_walk", i)):
            if t.id in prev:
                ious.append(float(tk.iou_matrix([prev[t.id]], [t.box])[0, 0]))
            prev[t.id] = t.box; ids.add(t.id)
    rows.append({"넣은 프레임": f"{step}장마다", "실제 FPS": 10 / step, "ID 수": len(ids), "이웃 IoU 평균": round(np.mean(ious), 3), "이웃 IoU 최소": round(min(ious), 3)})
display(pd.DataFrame(rows))
