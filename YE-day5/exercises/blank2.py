# ✏️ 빈칸 채우기 2 — FP16 으로 옮겨 담으면 얼마나 달라지나
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank2.py
from yecommon import *
check_blanks(__file__)
w32 = W1.astype(np.float32)
w16 = w32.astype(np.____)                                  # ① FP16 그릇으로
err = np.abs(w16.astype(np.float32) - w32).____()          # ② 가장 큰 차이
ratio = w16.nbytes / w32.____                              # ③ 메모리 비율 (바이트 수)
print(f"가중치 {w32.size}개 · 값 범위 {w32.min():.4f} ~ {w32.max():.4f} | 가장 큰 차이 {err:.2e} | 메모리 {ratio:.2f}배")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert w16.dtype == np.float16 and ratio == 0.5
assert err < 5e-4, "FP16 차이는 값 크기의 0.1% 수준이어야 합니다"
print("💡 차이 0 — .pt 의 가중치가 이미 FP16 으로 저장돼 있기 때문" if err == 0 else f"차이 {err:.1e}")
print("✅ 통과")
print('💡 정리: 이 가중치는 .pt 에 이미 FP16 으로 저장돼 있어 FP16 으로 옮겨도 차이가 0 이고, 메모리는 정확히 절반이 된다. FP16 엔진의 작은 차이는 활성값 계산에서 생긴다.')
