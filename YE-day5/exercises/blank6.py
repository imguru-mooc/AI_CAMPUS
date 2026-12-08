# ✏️ 빈칸 채우기 6 — 계산량 비율과 FPS/W
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank6.py
from yecommon import *
check_blanks(__file__)
ratio = {s: round((s / 640) ** ____, 3) for s in [640, 480, 320]}     # ① 넓이 = 한 변 비율의 제곱
print("넓이 (계산량) 비율:", ratio)
fps, mw = 60.0, 12000                                                  # 예: 60 FPS 를 12000 mW 로
fps_per_w = fps / (mw / ____)                                          # ② mW → W
print(f"FPS/W = {fps_per_w:.1f}")
best = max([("15W", 38.0, 7000), ("MAXN", 60.0, 12000)], key=lambda r: r[1] / (r[____] / 1000))   # ③ 전력 칸 번호
print("FPS/W 가 높은 쪽:", best[0])

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert ratio == {640: 1.0, 480: 0.562, 320: 0.25}
assert fps_per_w == 5.0 and best[0] == "15W"
print("✅ 통과 — 이 연습 숫자에서는 15W 가 FPS (38) 는 낮아도 FPS/W (5.4) 는 MAXN (5.0) 보다 높다")
print('💡 정리: 입력 크기의 효과는 제곱 (480 = 0.56, 320 = 0.25). FPS/W = FPS ÷ W — mW 는 1000 으로 나눠 W 로.')
