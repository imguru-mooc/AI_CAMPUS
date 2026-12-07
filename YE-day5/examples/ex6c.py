# ▶ 예제 6-C — 6교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex6c.py
from yecommon import *
pl = load("tools.power_log")
mode = power_mode()
csv_ = PROJ / "docs" / "power_sweep.csv"
rows = pd.read_csv(csv_).to_dict("records") if csv_.exists() else []
for sz in [640, 480]:
    out = PROJ / "outputs" / f"soak_{mode}_{sz}.csv"
    pw = pl.record_during([sys.executable, "-m", "tools.soak", "--engine", f"models/helmet_v0.3_{sz}_fp16.engine",
                           "--video", str(VIDEOS["worker_cam"]), "--seconds", "30", "--out", str(out)], cwd=PROJ)
    fps_ = pd.read_csv(out)
    rows.append({"mode": mode, "imgsz": sz, "fps": round(fps_["fps"].mean(), 1), "vdd_in_w": round(pw["vdd_in_mw"].mean() / 1000, 2),
                 "temp_max_c": round(pw["temp_max_c"].max(), 1), "gpu_mhz": round(pw["gpu_mhz"].mean())})
sweep = pd.DataFrame(rows).drop_duplicates(["mode", "imgsz"], keep="last").reset_index(drop=True)
sweep["fps_per_w"] = (sweep["fps"] / sweep["vdd_in_w"]).round(2)
sweep.to_csv(csv_, index=False)
display(sweep)
