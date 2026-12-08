# ▶ 예제 6B — 6교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex6b.py
from yecommon import *
# 사건 기록 → 경보 판단 (쿨다운) → 40핀. 영상 시각 그대로 다시 흘리기
el, gm = load("safetycam.event_log"), load("safetycam.gpio_alarm")
ga, alarm = gm.GpioAlarm(on_sec=1), el.Alarm(10.0)
ev = pd.read_csv(POUT / "events_worker_cam.csv")                     # 직접 구현 6-1 의 결과
t0, start = time.perf_counter(), ev["time_s"].min() - 1.0
print(f"영상 시각에 맞춰 사건을 다시 흘립니다 (약 {ev['time_s'].max() - start:.0f}초) — 보드를 보세요")
rings = 0
for r in ev.itertuples():
    time.sleep(max(0.0, (r.time_s - start) - (time.perf_counter() - t0)))   # 그 사건의 시각까지 기다리기
    e = {"kind": r.kind, "rule": r.rule, "key": int(r.track_id), "t": r.time_s}
    if alarm.should_ring(e):
        rings += 1
        ga.ring(f"{r.rule} ID {r.track_id}")
        what = "🔔 경보 (LED · 부저 1초)"
    else:
        what = "기록만" + (" (쿨다운 10초 안)" if r.kind == "start" else "")
    print(f"{r.time_s:6.2f}s  {r.kind:5s}  {r.rule}  ID {r.track_id}  → {what}")
time.sleep(ga.on_sec + 0.3)                                            # 마지막 경보가 다 울릴 때까지
print(f"경보 {rings}번 · 사건 {len(ev)}줄")
