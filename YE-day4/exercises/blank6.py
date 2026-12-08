# ✏️ 빈칸 채우기 6 — 가짜 탐지기로 실시간 루프 연습
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank6.py
from yecommon import *
check_blanks(__file__)
class SlowDetector:                                  # 탐지 대신 정해진 시간만 쉬는 가짜 탐지기
    backend = "fake"
    def __init__(self, ms):
        self.ms = ms
    def detect(self, frame):
        time.sleep(self.ms / 1000)
        return []

vs = load("safetycam.video_source")
src = vs.VideoSource(VIDEOS["store_cam"], realtime=True)
det = SlowDetector(50)
n, t0 = 0, time.perf_counter()
while n < 60:
    ok, frame = src.____()                           # ① 다음 프레임
    dets = det.detect(frame)
    n += 1
fps = n / (time.perf_counter() - ____)               # ② 벽시계 FPS
print(f"처리 {n}장 · FPS {fps:.1f} · 버림 {src.____}")    # ③ 건너뛴 프레임 수
src.release()

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인 (실행 예 — 숫자는 장치마다 조금씩 다름)
assert 12 < fps < 22, f"50 ms 처리면 약 19 FPS 근처여야 합니다 (지금 {fps:.1f})"
assert src.dropped > 15, "예산보다 느리므로 건너뛴 프레임이 쌓여야 합니다"
print("✅ 통과")
print('💡 정리: 처리 시간이 예산보다 길면 벽시계 FPS ≈ 1000 ÷ 처리 ms 로 떨어지고, 그만큼 dropped 가 쌓인다.')
