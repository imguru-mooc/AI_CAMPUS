# ▶ 예제 2A — 2교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex2a.py
from yecommon import *
for t in [np.float32, np.float16]:
    fi = np.finfo(t)
    print(f"{t.__name__:8s} 비트 {fi.bits:2d} | 가장 큰 값 {float(fi.max):.6g} | 1 근처 간격 {float(fi.eps):.3g}")
vals = np.array([0.35, 0.123456, 640.7, 1000.3, 70000.0], dtype=np.float32)
with np.errstate(over="ignore"):                       # 70000 은 FP16 을 넘친다 — 경고 대신 inf 로
    half = vals.astype(np.float16)
    display(pd.DataFrame({"FP32": vals, "FP16 에 담으면": half.astype(np.float32), "차이": half.astype(np.float32) - vals}))
