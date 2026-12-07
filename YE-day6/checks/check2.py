# ✅ 직접 구현 2-1 확인 — python3 ye.py check 2
from yecommon import *
# ✅ 확인 — 정해진 작은 예 + 실제 영상
tk = load("safetycam.tracker")
from safetycam.detector import Detection
P = lambda x, c: Detection((x, 0, x + 50, 100), 0, "person", c)
tr = tk.Tracker()
seq = [[P(0, 0.9)], [P(5, 0.9)], [P(10, 0.2)], [], [], [P(25, 0.8)]]          # 높음 → 낮음 (2단계) → 두 장 사라짐 → 다시
out = [[t.id for t in tr.update(f)] for f in seq]
print("작은 예:", out)
assert out == [[], [1], [1], [], [], [1]], "낮은 점수로 잇고, 사라져도 기다렸다가 같은 ID 로 (예측한 자리)"
tr = tk.Tracker(buffer=0); out0 = [[t.id for t in tr.update(f)] for f in seq]
assert out0[-1] == [] and tr.tracks[-1].id == 2, "buffer=0 이면 지워지고 새 ID 2 (아직 확정 전)"
tr = tk.Tracker(); tr.update([P(0, 0.9)]); tr.update([P(0, 0.9), P(2, 0.5)])
assert len(tr.tracks) == 1, "이어진 트랙과 겹치는 0.5 상자는 중복 — 새 트랙을 만들지 않음"

def count_ids(video, **kw):
    tr, ids = tk.Tracker(**kw), set()
    for i in range(len(DETS[video]["frames"])):
        ids |= {t.id for t in tr.update(dets_at(video, i))}
    return len(ids)
n1, n2 = count_ids("one_by_one"), count_ids("people_walk")
print(f"one_by_one ID {n1}개 (1교시 단순 추적기 10개) · people_walk ID {n2}개")
assert n1 == 1 and n2 == 6, (n1, n2)
print("✅ safetycam/tracker.py (Track · Tracker) 완성")
