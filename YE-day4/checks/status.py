# 8교시 점검 — python3 ye.py status
from yecommon import *

checks = []
def _chk(name, fn):
    try:
        checks.append((name, bool(fn())))
    except Exception as e:
        checks.append((name, False)); print("  ↳", name, "→", repr(e)[:110])

_chk("tools/device_info.py · docs/DEVICE.md (1교시)", lambda: "| 항목 | 값 |" in load("tools.device_info").write_device_md({"a": 1}, DAYDIR / "outputs" / "_s.md").read_text() and (PROJ / "docs/DEVICE.md").exists())
_chk("tools/power_log.py · docs/power_*.csv (2교시)", lambda: load("tools.power_log").parse_line("RAM 1/2MB GR3D_FREQ 5%@[9]")["gpu_pct"] == 5 and list((PROJ / "docs").glob("power_*.csv")))
_chk("safetycam/trt_runtime.py · models/helmet_v0.3.engine (3교시)", lambda: (PROJ / "models/helmet_v0.3.engine").exists() and load("safetycam.trt_runtime").TRTModel(PROJ / "models/helmet_v0.3.engine")(np.zeros((1, 3, 640, 640), np.float32))[0].shape == (1, 300, 6))
vs = None
def _vs():
    global vs
    vs = load("safetycam.video_source"); s = vs.VideoSource(VIDEOS["worker_cam"], realtime=True); s.read(); time.sleep(0.2); s.read(); s.release()
    return s.dropped >= 4
_chk("VideoSource realtime (4교시)", _vs)
_chk("FolderSource · StreamSource · open_source (5교시)", lambda: all(hasattr(vs, n) for n in ["FolderSource", "StreamSource", "open_source"]))
_chk("detector.py (TensorRT) · run_stream · main (6교시)", lambda: hasattr(load("safetycam.detector"), "letterbox") and hasattr(load("safetycam.app"), "run_stream") and hasattr(load("safetycam.app"), "main"))
_chk("engine_cache.ensure_engine · bench.csv 보드 행 (7교시)", lambda: hasattr(load("safetycam.engine_cache"), "ensure_engine")
     and pd.read_csv(PROJ / "deploy/bench.csv")["platform"].str.contains("Jetson").sum() >= 1)
_chk("config.yaml v0.4 (engine · source_onnx · realtime)", lambda: (lambda c: c["detector"]["model_path"].endswith(".engine") and c["detector"].get("source_onnx") and c["source"]["realtime"])(yaml.safe_load(open(PROJ / "config.yaml"))))
for name, ok in checks:
    print(("✅ " if ok else "❌ ") + name)
log = (DAYDIR / ".ye_answer_log").read_text().strip() if (DAYDIR / ".ye_answer_log").exists() else ""
print("열어 본 정답:", log.replace("\n", " · ") if log else "(없음)")
n = sum(ok for _, ok in checks)
print(f"{n} / {len(checks)}" + (" — v0.4 완성 🎉" if n == len(checks) else " — ❌ 줄은 그 교시로 돌아가 고치세요"))
