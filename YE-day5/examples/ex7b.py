# ▶ 예제 7B — 7교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex7b.py
from yecommon import *
prof = load("tools.profiles")
be = load("tools.build_engine")
acc = pd.read_csv(PROJ / "docs" / "precision_all.csv")
b7 = pd.read_csv(PROJ / "docs" / "bench_v05.csv")
model = b7[b7["kind"] == "model"][["engine", "mean_ms", "p95_ms"]].rename(columns={"mean_ms": "model_ms", "p95_ms": "model_p95"})
pipe = b7[b7["kind"] == "pipeline"][["engine", "fps", "p95_ms"]].rename(columns={"fps": "pipe_fps", "p95_ms": "pipe_p95"})
table = acc[["engine", "precision", "imgsz", "map50", "map50_95"]].merge(model, on="engine").merge(pipe, on="engine")
table["name"] = table["engine"]
display(table.drop(columns="name"))
picked = prof.pick_profiles(table)
print("\n고른 프로파일:", picked)
row = {r["engine"]: r for r in table.to_dict("records")}
cfg_path = PROJ / "config.yaml"
shutil.copy(cfg_path, cfg_path.with_name("config.yaml.bak"))
cfg = yaml.safe_load(open(cfg_path))
cfg["profile"] = "balanced"
cfg["profiles"] = {}
for k, eng in picked.items():
    r = row[eng]
    o2m = eng.endswith("_o2m.engine")
    cfg["profiles"][k] = {"model_path": f"models/{eng}", "source_onnx": str(be.onnx_for(int(r["imgsz"]), r["precision"], o2m)),
                          "precision": r["precision"], "imgsz": int(r["imgsz"])}
cfg["output"]["video"] = "outputs/v05_store_cam.mp4"
cfg_path.write_text("# SafetyCam Edge v0.5 설정 — profile 을 바꾸거나 python3 -m safetycam.app --profile fast 로 고른다\n"
                    + yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False, default_flow_style=None))
print(cfg_path.read_text())
