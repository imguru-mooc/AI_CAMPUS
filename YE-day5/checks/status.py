# 8교시 점검 — python3 ye.py status
from yecommon import *

checks = []
def _chk(name, fn):
    try:
        checks.append((name, bool(fn())))
    except Exception as e:
        checks.append((name, False)); print("  ↳", name, "→", repr(e)[:110])

def _meta(name):
    p = E / (name + ".json")
    return json.loads(p.read_text()) if p.exists() else {}

_chk("tools/build_engine.py · engine_cache (extra) · 640 FP16 엔진 (1교시)", lambda: hasattr(load("tools.build_engine"), "build_engine")
     and "extra" in load("safetycam.engine_cache").ensure_engine.__code__.co_varnames and (E / "helmet_v0.3_640_fp16.engine").exists() and _meta("helmet_v0.3_640_fp16").get("precision") == "fp16")
_chk("tools/evaluate.py · compare_precisions · docs/precision_640.csv (2교시)", lambda: hasattr(load("tools.evaluate"), "evaluate")
     and load("tools.precision_table").compare_precisions([{"precision": "fp32", "map50_95": 0.5, "ms": 10}]) is not None and (PROJ / "docs/precision_640.csv").exists())
_chk("safetycam/calib.py · 640 INT8 엔진 (3교시)", lambda: hasattr(load("safetycam.calib"), "Int8Calibrator") and (E / "helmet_v0.3_640_int8.engine").exists()
     and _meta("helmet_v0.3_640_int8").get("precision") == "int8")
_chk("tools/trtexec_log.py (parse_summary) · outputs/trtexec_*.log (4교시)", lambda: load("tools.trtexec_log").parse_summary("[I] Throughput: 12.5 qps") == {"throughput_qps": 12.5}
     and list((PROJ / "outputs").glob("trtexec_*.log")))
_chk("postprocess.decode_raw · detector v0.5 · docs/precision_640_int8.csv (5교시)", lambda: len(load("safetycam.postprocess").decode_raw(RAWOUT["o2m"], 0.35, float(RAWOUT["r"]), tuple(int(v) for v in RAWOUT["pad"]))[0]) == len(RAWOUT["ref_o2m"])
     and "end2end" in open(PROJ / "safetycam/detector.py").read() and hasattr(load("tools.precision_table"), "ap_drop") and (PROJ / "docs/precision_640_int8.csv").exists())
_chk("power_log (record_during · soak_summary) · docs/power_sweep.csv · docs/soak_10min.csv (6교시)", lambda: all(hasattr(load("tools.power_log"), n) for n in ["record_during", "soak_summary"])
     and (PROJ / "docs/power_sweep.csv").exists() and (PROJ / "docs/soak_10min.csv").exists())
_chk("tools/bench.py (summarize) · docs/bench_v05.csv · tools/profiles.py (7교시)", lambda: load("tools.bench").summarize([10, 11, 12, 13, 50])["p95_ms"] == 42.6
     and (PROJ / "docs/bench_v05.csv").exists() and hasattr(load("tools.profiles"), "pick_profiles"))
_chk("config.yaml v0.5 (profiles accurate · balanced · fast) · MODEL_CARD 배포 구성", lambda: set(yaml.safe_load(open(PROJ / "config.yaml")).get("profiles", {})) == {"accurate", "balanced", "fast"}
     and "--profile" in open(PROJ / "safetycam/app.py").read() and "## 배포 구성" in (PROJ / "deploy/MODEL_CARD.md").read_text())
for name, ok in checks:
    print(("✅ " if ok else "❌ ") + name)
log = (DAYDIR / ".ye_answer_log").read_text().strip() if (DAYDIR / ".ye_answer_log").exists() else ""
print("열어 본 정답:", log.replace("\n", " · ") if log else "(없음)")
n = sum(ok for _, ok in checks)
print(f"{n} / {len(checks)}" + (" — v0.5 완성 🎉" if n == len(checks) else " — ❌ 줄은 그 교시로 돌아가 고치세요"))
