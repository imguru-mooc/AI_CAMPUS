# ▶ 예제 2A — 2교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex2a.py
from yecommon import *
pl = load("tools.power_log")
q = sh("nvpmodel -q")                                                 # 권한 없이도 읽힘 (안 되면 unknown)
mode = q.splitlines()[0].split(":")[1].strip() if "Power Mode" in q else "unknown"
import signal
LAB = HOME / "trt_lab"                                                # 수업 준비 8단계의 실습 폴더 (FP16 엔진)
idle = pl.record(seconds=10); idle["상태"] = "idle"
job = subprocess.Popen(["bash", "-c", f"for i in 1 2 3 4 5; do python3 detect_video.py {VIDEOS['hallway_walk']} > /dev/null; done"],
                       cwd=LAB, start_new_session=True)              # 탐지를 뒤에서 반복해 돌린다
busy = pl.record(seconds=25); busy["상태"] = "탐지 중"; busy["t"] += 10
os.killpg(job.pid, signal.SIGTERM)                                    # 뒤에서 돌던 탐지를 모두 끈다
log = pd.concat([idle, busy], ignore_index=True)
log.to_csv(PROJ / "docs" / f"power_{mode}.csv", index=False)
display(log.groupby("상태")[["gpu_pct", "gpu_mhz", "temp_max_c", "vdd_in_mw", "ram_used_mb"]].mean().round(1))
display(log.iloc[::10][["t", "상태", "gpu_pct", "vdd_in_mw", "temp_max_c"]])      # 5초마다 한 줄
print("저장:", PROJ / "docs" / f"power_{mode}.csv")
