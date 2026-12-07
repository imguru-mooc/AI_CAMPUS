# ✅ 직접 구현 2-1 확인 — python3 ye.py check 2
from yecommon import *
# ✅ 확인 — NVIDIA 문서에 실린 예시 줄 · 조각으로 시험 (Xavier 예시 줄 + Orin 형식 조각)
pl = load("tools.power_log")
DOC_XAVIER = ("RAM 1545/31919MB (lfb 7400x4MB) SWAP 0/15959MB (cached 0MB) CPU [0%@1190,0%@1190,0%@1190,0%@1190] "
              "EMC_FREQ 1%@408 GR3D_FREQ 0%@318 VIC_FREQ 0%@115 APE 150 MTS fg 0% bg 0% AO@38C GPU@39.5C Tdiode@43.25C PMIC@100C AUX@38.5C CPU@39.5C")
DOC_ORIN = "RAM 220/38955MB (lfb 847x4MB) GR3D_FREQ 99%@[1098,1098,1098] VDD_IN 4708mW/4708mW"
a, b = pl.parse_line(DOC_XAVIER), pl.parse_line(DOC_ORIN)
print("Xavier 예시 →", a)
print("Orin 조각  →", b)
assert a["ram_used_mb"] == 1545 and a["ram_total_mb"] == 31919
assert a["gpu_pct"] == 0 and a["gpu_mhz"] == 318
assert a["temp_max_c"] == 43.25, "PMIC@100C 를 빼야 합니다"
assert a["vdd_in_mw"] is None
assert b == {"ram_used_mb": 220, "ram_total_mb": 38955, "gpu_pct": 99, "gpu_mhz": 1098, "temp_max_c": None, "vdd_in_mw": 4708}
print("✅ tools/power_log.py 완성")
