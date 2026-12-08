# ✏️ 빈칸 채우기 7 — 100번 잰 값에서 평균 · p95 꺼내기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank7.py
from yecommon import *
check_blanks(__file__)
pp = load("safetycam.postprocess")
frame7 = get_frame(VIDEOS["store_cam"], 30)
for _ in range(10):                                         # warm-up
    pp.letterbox(frame7)
ms = []
for _ in range(100):
    t0 = time.perf_counter(); pp.letterbox(frame7); ms.append((time.perf_counter() - t0) * 1000)
mean = np.____(ms)                                          # ① 평균
p50 = np.percentile(ms, 50)
p95 = np.percentile(ms, ____)                               # ② 95 백분위
print(f"letterbox 720p→640 · 100번: mean {mean:.3f} · p50 {p50:.3f} · p95 {p95:.3f} · max {max(ms):.3f} ms · 이것만이면 {1000 / ____:.0f} FPS")   # ③ FPS = 1000 ÷ 평균

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert len(ms) == 100 and min(ms) <= p50 <= p95 <= max(ms)
assert abs(mean - sum(ms) / 100) < 1e-9
print("✅ 통과 — p95 는 '20번에 1번은 이보다 느리다'")
print("💡 정리: warm-up 뒤 100번 — 평균은 FPS 계산용, p50 은 보통, p95 는 '가끔' 의 크기. 실시간 예산은 p95 로 본다.")
