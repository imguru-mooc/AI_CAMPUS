# ▶ 예제 6A — 6교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex6a.py
from yecommon import *
# 배선 확인 — 7번 핀을 3번 켰다 끄기 (LED 깜빡 · 부저 삑)
ga = load("safetycam.gpio_alarm").GpioAlarm(line="PQ.06", on_sec=1)
if ga.test(3):
    print("✅ LED 가 3번 켜지고 부저가 3번 울렸으면 배선 OK")
else:
    print("➡️ 위 🔌 줄의 이유를 보고: sudo bash data/gpio_setup.sh → 다시 로그인 → 다시 실행")
