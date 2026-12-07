# 8교시 점검 — python3 ye.py status
from yecommon import *

checks = []
def _chk(name, fn):
    try:
        checks.append((name, bool(fn())))
    except Exception as e:
        checks.append((name, False)); print("  ↳", name, "→", repr(e)[:110])

def _ids(v):
    tr, ids = load("safetycam.tracker").Tracker(), set()
    for i in range(len(DETS[v]["frames"])):
        ids |= {t.id for t in tr.update(dets_at(v, i))}
    return len(ids)

def _rule_ok():
    r = load("safetycam.rules").DurationRule("x", 0.3, 0.2)
    ev = [e["kind"] for i, s in enumerate([{1}] * 4 + [set()] * 4) for e in r.update(i / 10, s)]
    return ev == ["start", "end"]

_chk("tracker.py — iou_matrix · greedy_match (1교시)", lambda: load("safetycam.tracker").greedy_match(np.array([[0.9, 0.1], [0.3, 0.6]]), 0.2)[0] == [(0, 0), (1, 1)])
_chk("tracker.py — Tracker (2교시: one_by_one ID 1)", lambda: _ids("one_by_one") == 1)
_chk("ppe.py — assign_ppe (3교시)", lambda: hasattr(load("safetycam.ppe"), "assign_ppe"))
_chk("zones.py · configs/worker.yaml (4교시)", lambda: load("safetycam.zones").Zone("a", [[0, 0], [1, 0], [1, 1], [0, 1]], 10, 10).contains((5, 5)) and (PROJ / "configs/worker.yaml").exists())
_chk("rules.py — DurationRule (5교시)", _rule_ok)
_chk("event_log.py — EventLog · Alarm · events_worker_cam.csv (6교시)", lambda: hasattr(load("safetycam.event_log"), "Alarm") and (POUT / "events_worker_cam.csv").exists())
_chk("gpio_alarm.py — GpioAlarm (6교시 40핀 · 없으면 콘솔로 대신)", lambda: hasattr(load("safetycam.gpio_alarm"), "GpioAlarm"))
_chk("pipeline.py · app.py --replay · events_store.csv (7교시)", lambda: hasattr(load("safetycam.pipeline"), "SafetyPipeline") and (lambda t: "--replay" in t and "GpioAlarm" in t)((PROJ / "safetycam/app.py").read_text()) and (POUT / "events_store.csv").exists())
_chk("config.yaml v0.6 (conf 0.10 · tracker · zones · rules · alarm.gpio)", lambda: (lambda c: c["detector"]["conf"] == 0.10 and {"tracker", "zones", "rules", "alarm", "events"} <= set(c) and "gpio" in c["alarm"])(yaml.safe_load(open(PROJ / "config.yaml"))))
_chk("MODEL_CARD.md 규칙 · 경보 절", lambda: "## 규칙 · 경보 (v0.6)" in (PROJ / "deploy/MODEL_CARD.md").read_text())
for name, ok in checks:
    print(("✅ " if ok else "❌ ") + name)
log = (DAYDIR / ".ye_answer_log").read_text().strip() if (DAYDIR / ".ye_answer_log").exists() else ""
print("열어 본 정답:", log.replace("\n", " · ") if log else "(없음)")
n = sum(ok for _, ok in checks)
print(f"{n} / {len(checks)}" + (" — v0.6 완성 🎉" if n == len(checks) else " — ❌ 줄은 그 교시로 돌아가 고치세요"))
