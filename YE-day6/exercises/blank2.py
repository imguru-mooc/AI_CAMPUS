# ✏️ 빈칸 채우기 2 — 높은 점수 · 낮은 점수 나누기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank2.py
from yecommon import *
check_blanks(__file__)
dets2 = dets_at("people_walk", 40)                               # 점수 0.10 이상 · 모든 클래스
people = [d for d in dets2 if d.cls == ____]                     # ① 사람만
high = [d for d in people if d.conf >= 0.35]
low = [d for d in people if 0.10 <= d.conf and d not in ____]     # ② 1단계에 든 것은 빼고
for d in sorted(people, key=lambda d: -d.____):                  # ③ 점수 높은 순
    print(f"{'1단계' if d in high else '2단계'}  점수 {d.conf:.3f}  상자 {tuple(round(v) for v in d.xyxy)}")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert len(high) + len(low) == len(people) and all(d.conf >= 0.35 for d in high) and all(d.conf < 0.35 for d in low)
assert [round(d.conf, 3) for d in high] == [0.889, 0.626, 0.352], [d.conf for d in high]
tk = load("safetycam.tracker")
print("높은 점수 0.889 상자와 0.352 상자의 IoU:", round(float(tk.iou_matrix([high[0].xyxy], [high[2].xyxy])[0, 0]), 3), "→ 같은 사람의 중복 상자")
print("✅ 통과")
print('💡 정리: 1단계 = 사람 · 점수 ≥ high, 2단계 = low ≤ 점수 < high (경계 high 는 1단계 쪽). 40번 프레임의 0.352 상자는 0.889 상자의 중복 — dup_iou 가 거른다.')
