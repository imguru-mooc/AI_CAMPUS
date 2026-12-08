# ✏️ 빈칸 채우기 5 — 켜짐 지연만 있는 가장 짧은 규칙
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank5.py
from yecommon import *
check_blanks(__file__)
tk = load("safetycam.tracker"); pp = load("safetycam.ppe")
tr, cond = tk.Tracker(), []
for i in range(len(DETS["hallway_walk"]["frames"])):
    d = dets_at("hallway_walk", i); r = pp.assign_ppe(tr.update(d), d)
    cond.append(r.get(4, ("none",))[0] == "head")                     # ID 4 가 이번 프레임에 head 인가
fps = DETS["hallway_walk"]["____"]                                    # ① 이 영상의 FPS
since, on, starts = None, False, []
for i, c in enumerate(cond):
    t = i / fps
    if c:
        if since is None:
            since = t
        if not on and t - since >= ____:                              # ② 1.0초 이어지면
            on = True; starts.append((round(since, 1), round(t, 1)))
    else:
        since, on = ____, False                                       # ③ 끊기면 '언제부터' 를 지움
print("ID 4 가 head 인 프레임:", sum(cond), "/ 처음 켜질 때마다 세면", sum(1 for a, b in zip([False] + cond, cond) if b and not a), "번")
print("1.0초 규칙의 시작 (처음 참 → 시작 판정):", starts)

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert fps == 10.0 and starts == [(4.9, 5.9)], starts
print("✅ 통과 — 4.9초에 처음 참, 1.0초 뒤 5.9초에 시작 판정 (꺼짐 지연이 없어 끊기면 바로 꺼짐 → 직접 구현에서 보완)")
print('💡 정리: t = 번호 ÷ fps · 이어진 시간 = t − since ≥ on_sec 이면 시작 · 끊기면 since = None. 꺼짐 지연은 직접 구현 5-1 에서.')
