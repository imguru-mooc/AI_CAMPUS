# SafetyCam Edge — tegrastats 한 줄 읽기 · 기록
import re, subprocess, time
import pandas as pd


def parse_line(line):
    """tegrastats 한 줄 → dict (RAM · GPU · 온도 · 전력)"""
    out = {}
    # ① RAM 사용 / 전체 (MB)
    m = re.search(r"RAM (\d+)/(\d+)MB", line)
    if m:
        out["ram_used_mb"], out["ram_total_mb"] = int(m.group(1)), int(m.group(2))
    # ② GPU 사용률 % 와 클럭 MHz — 'GR3D_FREQ 0%@318' 와 'GR3D_FREQ 99%@[1098,1098]' 둘 다
    m = re.search(r"GR3D_FREQ (\d+)%(?:@\[?(\d+))?", line)
    if m:
        out["gpu_pct"] = int(m.group(1))
        out["gpu_mhz"] = int(m.group(2)) if m.group(2) else None
    # ③ 온도 — 이름@숫자C 를 모두 찾아 가장 높은 값 (PMIC 는 고정값이라 뺀다)
    temps = [float(t) for name, t in re.findall(r"(\w+)@(-?[\d.]+)C", line) if name != "PMIC"]
    out["temp_max_c"] = max(temps) if temps else None
    # ④ 보드 전체 입력 전력 VDD_IN (현재 mW) — 없으면 None
    m = re.search(r"VDD_IN (\d+)mW", line)
    out["vdd_in_mw"] = int(m.group(1)) if m else None
    return out


def record(seconds=10, interval_ms=500):
    """tegrastats 를 seconds 초 동안 돌려 표로 돌려준다 (보드에서만)"""
    p = subprocess.Popen(["tegrastats", "--interval", str(interval_ms)], stdout=subprocess.PIPE, text=True)
    rows, t0 = [], time.time()
    try:
        for line in p.stdout:
            rows.append({"t": round(time.time() - t0, 1), **parse_line(line)})
            if time.time() - t0 >= seconds:
                break
    finally:
        p.terminate()
    return pd.DataFrame(rows)


# ── record_during (v0.5 · 6교시) — 명령이 도는 동안 tegrastats 기록 ──
def record_during(cmd, interval_ms=1000, cwd=None):
    """cmd (목록) 가 끝날 때까지 tegrastats 를 기록 → 표 (time 열 = 절대 시각, 초)"""
    job = subprocess.Popen(cmd, cwd=cwd)
    p = subprocess.Popen(["tegrastats", "--interval", str(interval_ms)], stdout=subprocess.PIPE, text=True)
    rows = []
    try:
        for line in p.stdout:
            rows.append({"time": round(time.time(), 2), **parse_line(line)})
            if job.poll() is not None:
                break
    finally:
        p.terminate(); job.wait()
    return pd.DataFrame(rows)
# ── end record_during ──


# ── soak_summary (v0.5 · 6교시) — 연속 실행 기록 요약 ──
def soak_summary(power, fps, every=60):
    """tegrastats 기록 + FPS 기록 → every 초 구간별 평균 표 · (마지막 ÷ 처음 − 1) × 100"""
    # ① 두 기록 중 이른 시각
    t0 = min(power["time"].min(), fps["time"].min())
    # ② 구간 번호 열
    p = power.assign(win=((power["time"] - t0) // every).astype(int))
    f = fps.assign(win=((fps["time"] - t0) // every).astype(int))
    # ③ 구간별 평균을 합치고 FPS/W
    tab = f.groupby("win")["fps"].mean().to_frame().join(p.groupby("win")[["gpu_mhz", "temp_max_c", "vdd_in_mw"]].mean(), how="inner")
    tab["fps_per_w"] = tab["fps"] / (tab["vdd_in_mw"] / 1000)
    # ④ 처음 대비 마지막 FPS 변화 (%)
    change = round((tab["fps"].iloc[-1] / tab["fps"].iloc[0] - 1) * 100, 1)
    return tab.round(2), change
# ── end soak_summary ──
