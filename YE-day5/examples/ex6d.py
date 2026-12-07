# ▶ 예제 6D — 6교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex6d.py
from yecommon import *
pl = load("tools.power_log")
print("전원 모드:", power_mode(), "— MAXN_SUPER 가 아니면 sudo nvpmodel -m 2 후 다시")
out = PROJ / "outputs" / "soak_10min.csv"
pw10 = pl.record_during([sys.executable, "-m", "tools.soak", "--engine", "models/helmet_v0.3_640_fp16.engine",
                         "--video", str(VIDEOS["worker_cam"]), "--seconds", "600", "--out", str(out)], cwd=PROJ)
tab10, ch10 = pl.soak_summary(pw10, pd.read_csv(out), every=60)
tab10.to_csv(PROJ / "docs" / "soak_10min.csv")
display(tab10)
print(f"처음 1분 대비 마지막 1분 FPS 변화: {ch10}%")
