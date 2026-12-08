# ✏️ 빈칸 채우기 4 — 영상의 FPS · 프레임 수 · 예산 계산
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank4.py
from yecommon import *
check_blanks(__file__)
cap = cv2.VideoCapture(str(VIDEOS["worker_cam"]))
fps = cap.get(____)                                   # ① 초당 프레임 수
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))            # 전체 프레임 수
cap.release()
sec = n / ____                                        # ② 재생 시간 (초)
budget_ms = ____ / fps                                # ③ 한 프레임 예산 (ms)
print(f"FPS {fps:.0f} · {n} 프레임 · {sec:.1f} 초 · 한 프레임 예산 {budget_ms:.1f} ms")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert round(fps) == 30 and n > 500
assert abs(sec - n / 30) < 0.01
assert abs(budget_ms - 33.33) < 0.01
print("✅ 통과")
print('💡 정리: 30 FPS 의 한 프레임 예산은 1000 ÷ 30 = 33.3 ms — 처리가 이보다 길면 카메라에서는 프레임이 지나가 버린다.')
