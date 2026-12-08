# ✏️ 빈칸 채우기 3 — 머리 자리 계산과 중심점 검사
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank3.py
from yecommon import *
check_blanks(__file__)
dets3 = dets_at("store_aisle", 70, 0.35)
person = max([d for d in dets3 if d.cls == 0], key=lambda d: d.xyxy[2])          # 가장 오른쪽 사람
head = [d for d in dets3 if d.cls == 2][0]
x1, y1, x2, y2 = person.xyxy
h = y2 - y1
region = (x1, y1 - 0.10 * h, x2, y1 + ____ * h)                                   # ① 아래로 상자 높이의 35%
cx, cy = (head.xyxy[0] + head.xyxy[____]) / 2, (head.xyxy[1] + head.xyxy[3]) / 2  # ② 중심 x 는 x1 과 x2 의 평균
inside = region[0] <= cx <= region[2] and region[1] <= cy <= region[____]         # ③ 위 · 아래 끝 사이
print(f"사람 {tuple(round(v) for v in person.xyxy)} → 머리 자리 {tuple(round(v) for v in region)}")
print(f"head 중심 ({cx:.0f}, {cy:.0f}) → {'이 사람의 머리' if inside else '다른 곳'}")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert abs(region[3] - (y1 + 0.35 * h)) < 1e-6 and abs(cx - (head.xyxy[0] + head.xyxy[2]) / 2) < 1e-6
assert inside, "70번 프레임 오른쪽 사람의 head 는 머리 자리 안에 있어야 합니다"
print("✅ 통과")
print('💡 정리: 머리 자리 = (x1, y1 − 0.1h, x2, y1 + 0.35h), 부품 중심이 그 안이면 그 사람의 것. 중심 x = (xyxy[0] + xyxy[2]) / 2.')
