# ▶ 예제 1B — 1교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex1b.py
from yecommon import *
di = load("tools.device_info")
info = di.collect()
path = di.write_device_md(info, PROJ / "docs" / "DEVICE.md")
print(path.read_text())
