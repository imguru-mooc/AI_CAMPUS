# SafetyCam Edge — 엔진 빌드: TensorRT 파이썬 API (Builder) 로 정밀도 · workspace 를 골라 만든다 (v0.5)
#   cd ~/work/safetycam-edge && python3 -m tools.build_engine --precision fp16 --imgsz 640
import argparse, sys, time
from pathlib import Path
import tensorrt as trt

ONNX = {(640, "e2e"): "deploy/helmet_v0.3.onnx",          # Day 3 — NMS-free (1, 300, 6)
        (480, "e2e"): "deploy/helmet_v0.3_480.onnx",      # 같은 모델 · 480 으로 export
        (640, "o2m"): "deploy/helmet_v0.3_o2m.onnx"}      # 같은 모델 · one-to-many (1, 7, 8400) — INT8 용 (3교시)
PRECISIONS = ("fp32", "fp16", "int8")


def onnx_for(imgsz, precision, o2m=False):
    """INT8 은 늘 one-to-many ONNX (JetPack 6), FP32 · FP16 은 NMS-free ONNX (o2m=True 면 one-to-many — 5교시 비교용)"""
    key = (imgsz, "o2m" if precision == "int8" or o2m else "e2e")
    if key not in ONNX:
        raise ValueError(f"imgsz {imgsz} · {precision} 에 맞는 ONNX 가 없습니다 — 있는 것: {sorted(ONNX)}")
    return Path(ONNX[key])


def engine_path_for(imgsz, precision, o2m=False):
    """640, fp16 → models/helmet_v0.3_640_fp16.engine — 이름만 보고 크기 · 정밀도를 안다 (one-to-many FP 엔진은 _o2m)"""
    tail = "_o2m" if o2m and precision != "int8" else ""
    return Path("models") / f"helmet_v0.3_{imgsz}_{precision}{tail}.engine"


def build_engine(onnx_path, out_path, precision="fp16", workspace_gb=2.0, calibrator=None):
    """ONNX → TensorRT 엔진 파일 (out_path). precision: fp32 · fp16 · int8 (int8 은 calibrator 가 꼭 필요)"""
    if precision not in PRECISIONS:
        raise ValueError(f"precision 은 {PRECISIONS} 중 하나: {precision}")
    if precision == "int8" and calibrator is None:
        raise ValueError("INT8 은 보정기 (calibrator) 가 필요합니다 — 3교시 safetycam/calib.py")
    logger = trt.Logger(trt.Logger.WARNING)
    # ① 빌더 · 빈 네트워크 · ONNX 파서 → ONNX 를 읽어 네트워크를 채운다
    builder = trt.Builder(logger)
    network = builder.create_network(0)
    parser = trt.OnnxParser(network, logger)
    if not parser.parse(Path(onnx_path).read_bytes()):
        raise RuntimeError("ONNX 를 읽지 못했습니다: " + "; ".join(str(parser.get_error(i)) for i in range(parser.num_errors)))
    # ② 빌드 설정 — workspace (커널을 시험해 볼 때 쓰는 메모리 한도, 바이트)
    config = builder.create_builder_config()
    config.set_memory_pool_limit(trt.MemoryPoolType.WORKSPACE, int(workspace_gb * (1 << 30)))
    # ③ 정밀도 — FP16 허용 (INT8 일 때도: INT8 이 안 되는 층은 FP16 으로), INT8 이면 보정기까지
    if precision in ("fp16", "int8"):
        config.set_flag(trt.BuilderFlag.FP16)
    if precision == "int8":
        config.set_flag(trt.BuilderFlag.INT8)
        config.int8_calibrator = calibrator
    # ④ 빌드 → 바이트를 파일로 저장하고 경로를 돌려준다
    data = builder.build_serialized_network(network, config)
    if data is None:
        raise RuntimeError("빌드 실패 — 위의 [E] 메시지를 보세요")
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    return Path(out_path)


def main(argv=None):
    from safetycam.engine_cache import ensure_engine
    from safetycam.trt_runtime import TRTModel
    ap = argparse.ArgumentParser(description="SafetyCam Edge 엔진 빌드 (TensorRT Builder API)")
    ap.add_argument("--precision", default="fp16", choices=PRECISIONS)
    ap.add_argument("--imgsz", type=int, default=640)
    ap.add_argument("--workspace", type=float, default=2.0, help="GiB (기본 2)")
    ap.add_argument("--calib", default="deploy/calib", help="INT8 보정 사진 폴더 (3교시)")
    ap.add_argument("--o2m", action="store_true", help="FP32 · FP16 도 one-to-many ONNX 로 (5교시 공정 비교)")
    a = ap.parse_args(argv)
    onnx, out = onnx_for(a.imgsz, a.precision, a.o2m), engine_path_for(a.imgsz, a.precision, a.o2m)
    cal = None
    if a.precision == "int8":
        from safetycam.calib import Int8Calibrator
        cal = Int8Calibrator(a.calib, a.imgsz, cache=out.with_suffix(".calib"))
    print(f"🔨 {onnx} → {out} · {a.precision} · workspace {a.workspace} GiB (몇 분 걸릴 수 있습니다)")
    t0 = time.perf_counter()
    path, built = ensure_engine(out, onnx, a.imgsz, build=lambda o, s: build_engine(o, out, a.precision, a.workspace, cal),
                                extra={"precision": a.precision})
    print(f"{'🔨 빌드' if built else '♻️ 캐시'}: {path} ({path.stat().st_size / 1e6:.1f} MB · {time.perf_counter() - t0:.0f}초)")
    m = TRTModel(path)
    for t in m.inputs + m.outputs:
        print(f"  {'입력' if t in m.inputs else '출력'}  {t['name']:8s} {t['shape']}")
    return path


if __name__ == "__main__":
    main()
