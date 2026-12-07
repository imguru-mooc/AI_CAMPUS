# ✅ 직접 구현 6-1 확인 — python3 ye.py check 6
from yecommon import *
# 함수 시험용으로 만든 3분 기록 (진짜 측정 아님): FPS 60 → 57 → 54, 온도 · 전력은 오르고 클럭은 내림
pl = load("tools.power_log")
assert hasattr(pl, "soak_summary"), "tools/power_log.py 에 soak_summary 가 없습니다 — python3 ye.py todo 6"
T0 = 1_700_000_000.0
fake_fps = pd.DataFrame({"time": T0 + 0.5 + np.arange(180), "fps": np.repeat([60.0, 57.0, 54.0], 60)})
fake_pow = pd.DataFrame({"time": T0 + np.arange(181), "gpu_mhz": np.r_[np.repeat([1020, 1020, 918], 60), 918],
                         "temp_max_c": np.r_[np.repeat([55.0, 62.0, 68.0], 60), 68.0], "vdd_in_mw": np.r_[np.repeat([12000, 12000, 11500], 60), 11500]})
tab6, ch6 = pl.soak_summary(fake_pow, fake_fps, every=60)
display(tab6); print("처음 대비 마지막 FPS 변화:", ch6, "%")
assert len(tab6), "표가 비었습니다 — ① ~ ④ 를 채웠나요?"
assert list(tab6.index) == [0, 1, 2], "② 같은 t0 로 구간 번호 (0, 1, 2) 를 붙였나요?"
assert list(tab6.columns) == ["fps", "gpu_mhz", "temp_max_c", "vdd_in_mw", "fps_per_w"]
assert tab6.loc[0, "fps_per_w"] == 5.0 and ch6 == -10.0
assert hasattr(pl, "parse_line") and hasattr(pl, "record_during"), "앞에서 만든 함수 (parse_line · record_during) 도 남아 있어야 합니다"
print("✅ tools/power_log.py (soak_summary) 완성")
