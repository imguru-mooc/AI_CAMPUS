# ▶ 예제 1B — 1교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex1b.py
from yecommon import *
# ▶ 예제 1-B — 가장 단순한 추적기: 큰 짝부터 잇고 · 남은 탐지는 새 ID · 남은 트랙은 바로 지움
tk = load("safetycam.tracker")
tracks, next_id, life = [], 1, {}                       # tracks: [(id, 상자)]
for i in range(len(DETS["one_by_one"]["frames"])):
    dets = [d for d in dets_at("one_by_one", i, 0.35) if d.cls == 0]
    matches, _, new_j = tk.greedy_match(tk.iou_matrix([b for _, b in tracks], [d.xyxy for d in dets]), 0.2)
    tracks = [(tracks[ti][0], dets[di].xyxy) for ti, di in matches]          # 이어진 트랙만 남김 (남은 트랙은 지움)
    for j in new_j:
        tracks.append((next_id, dets[j].xyxy)); next_id += 1                    # 남은 탐지 = 새 ID
    for tid, _ in tracks:
        life.setdefault(tid, []).append(i)
print("한 사람이 서 있는 영상인데 ID 가", len(life), "개:")
for tid, fr in life.items():
    print(f"  ID {tid:2d}: 프레임 {fr[0]:3d} ~ {fr[-1]:3d} ({len(fr)}장)")
