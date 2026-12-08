# ✏️ 빈칸 채우기 3 — 실제 가중치를 INT8 로 담았다가 되돌리기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank3.py
from yecommon import *
check_blanks(__file__)
w = W1.astype(np.float32).ravel()
scale = np.abs(w).max() / ____                                 # ① 눈금 = 가장 큰 크기 ÷ 127
q = np.clip(np.____(w / scale), -127, 127).astype(np.int8)     # ② 반올림 → 자르기 → INT8
deq = q.astype(np.float32) * ____                              # ③ 되돌리기 = 칸 번호 × 눈금
err = np.abs(deq - w)
print(f"눈금 1칸 = {scale:.5f} | 쓰인 칸 {len(np.unique(q))}개 / 255 | 오차 평균 {err.mean():.5f} · 최대 {err.max():.5f} (= 눈금의 절반 이하)")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert q.dtype == np.int8 and q.max() <= 127 and q.min() >= -127
assert abs(scale - np.abs(w).max() / 127) < 1e-9
assert err.max() <= scale / 2 + 1e-7, "반올림 오차는 눈금의 절반을 넘지 않습니다"
print("✅ 통과")
print('💡 정리: INT8 = 실수 ÷ 눈금을 반올림한 정수. 오차는 눈금의 절반 이하 — 눈금이 넓을수록 (드문 큰 값이 있을수록) 오차가 커진다.')
