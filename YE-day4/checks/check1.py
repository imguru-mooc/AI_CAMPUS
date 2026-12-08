# ✅ 직접 구현 1-1 확인 — python3 ye.py check 1
from yecommon import *
# ✅ 확인 — 예시 정보로 시험
di = load("tools.device_info")
p = di.write_device_md({"L4T": "36.4.4", "JetPack": "6.2.1"}, "safetycam-edge/docs/_device_test.md")
txt = Path(p).read_text()
assert "| 항목 | 값 |" in txt and "|---|---|" in txt, "표 머리 두 줄이 없습니다"
assert "| L4T | 36.4.4 |" in txt and "| JetPack | 6.2.1 |" in txt, "항목 줄이 없습니다"
assert txt.endswith("\n")
Path(p).unlink()
print(txt)
print("✅ tools/device_info.py 완성")
