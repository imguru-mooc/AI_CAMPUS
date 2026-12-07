# ▶ 예제 7E — 7교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex7e.py
from yecommon import *
acc = pd.read_csv(PROJ / "docs" / "precision_all.csv").set_index("engine")
b7 = pd.read_csv(PROJ / "docs" / "bench_v05.csv")
pipe = b7[b7["kind"] == "pipeline"].set_index("engine")
cfg = yaml.safe_load(open(PROJ / "config.yaml"))
card = PROJ / "deploy" / "MODEL_CARD.md"
old = card.read_text().split("\n## 배포 구성")[0].rstrip()            # 두 번 실행해도 한 번만
lines = ["", f"## 배포 구성 (v0.5 · Jetson Orin Nano Super · {power_mode()} · TensorRT {load('safetycam.engine_cache').trt_version()})",
         "| 프로파일 | 엔진 | 정밀도 | imgsz | mAP50-95 | head AP50 | 파이프라인 FPS | p95 ms |", "|---|---|---|---|---|---|---|---|"]
for k, p in cfg["profiles"].items():
    eng = Path(p["model_path"]).name
    a, b = acc.loc[eng], pipe.loc[eng]
    lines.append(f"| {k} | {eng} | {p['precision']} | {p['imgsz']} | {a['map50_95']:.4f} | {a['ap50_head']:.4f} | {b['fps']} | {b['p95_ms']} |")
lines += ["", "- 정확도: helmet3 val 206장 · numpy 평가기 (tools/evaluate.py · conf 0.001) / 속도: store_cam 150장 파이프라인 (tools/bench.py)",
          "- 기준: accurate = FP32 640 대비 mAP50-95 손실 ≤ 0.005 · balanced = 손실 ≤ 0.02 이고 15 FPS 이상 · fast = 가장 빠름",
          "- INT8: 보정 이미지 100장 (deploy/calib) · JetPack 6 에서는 one-to-many 출력 + NMS (safetycam/postprocess.py)"]
card.write_text(old + "\n" + "\n".join(lines) + "\n")
print("\n".join(lines))
v = PROJ / "outputs" / "v05_store_cam_fast.mp4"
if v.exists():
    k = min(200, int(cv2.VideoCapture(str(v)).get(cv2.CAP_PROP_FRAME_COUNT)) - 1)
    show(get_frame(v, k), [f"v0.5 — fast 프로파일 결과의 {k}번째 저장 프레임"], cols=1, size=8)
