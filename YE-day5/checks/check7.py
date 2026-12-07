# ✅ 직접 구현 7-1 확인 — python3 ye.py check 7
from yecommon import *
# 정해진 값 + 보드에서 잰 letterbox 시간 (값은 실행마다 다름)
bm = load("tools.bench")
s = bm.summarize([10, 11, 12, 13, 50])
print(s)
assert s, "dict 를 돌려줘야 합니다 — 뼈대의 return {} 를 바꿨나요?"
assert s == {"n": 5, "mean_ms": 19.2, "p50_ms": 12.0, "p95_ms": 42.6, "fps": 52.1}, "예시와 다릅니다 — 반올림 자리 (ms 2 · fps 1) 와 fps = 1000 ÷ 평균 확인"
assert all(type(v) in (int, float) for v in s.values()), "numpy 숫자가 아니라 보통 숫자로 (float() · int())"
pp = load("safetycam.postprocess")
fr = get_frame(VIDEOS["store_cam"], 30)
ms = []
for _ in range(100):
    t0 = time.perf_counter(); pp.letterbox(fr); ms.append((time.perf_counter() - t0) * 1000)
s2 = bm.summarize(ms)
print("letterbox 100번:", s2)
assert s2["n"] == 100 and s2["p50_ms"] <= s2["p95_ms"]
print("✅ tools/bench.py (summarize) 완성")
