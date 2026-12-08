# SafetyCam Edge — TensorRT 엔진 캐시 (v0.5: 정밀도 같은 조건을 extra 로 더 적는다)
import json, subprocess, time
from pathlib import Path


def trt_version():
    try:
        import tensorrt
        return tensorrt.__version__
    except ImportError:
        return "none"


TRTEXEC = "/usr/src/tensorrt/bin/trtexec"


def build_with_trtexec(onnx_path, imgsz):
    """trtexec 로 .onnx → .engine (FP32). 만들어진 엔진 경로를 돌려준다 — 로그는 엔진 옆 .log (Day 4)"""
    out = Path(onnx_path).with_suffix(".engine")
    cmd = [TRTEXEC, f"--onnx={onnx_path}", f"--saveEngine={out}"]
    print("🔨", " ".join(cmd), "(몇 분 걸립니다)")
    r = subprocess.run(cmd, capture_output=True, text=True)
    out.with_suffix(".log").write_text(r.stdout + r.stderr)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f"trtexec 실패 — 로그: {out.with_suffix('.log')}")
    return out


def ensure_engine(engine_path, onnx_path, imgsz=640, build=None, extra=None):
    """engine_path 가 쓸 수 있으면 그대로, 아니면 onnx_path 로 새로 빌드 → (경로, 빌드했나)
    extra: 기록에 더 적을 조건 dict (예: {"precision": "fp16"}) — 조건이 다르면 다시 빌드"""
    engine_path, onnx_path = Path(engine_path), Path(onnx_path)
    meta_path = engine_path.with_suffix(".json")
    want = {"source": onnx_path.name, "imgsz": imgsz, "tensorrt": trt_version(), **(extra or {})}
    # ① 엔진과 기록 파일이 있고, 기록이 지금 조건과 같고, .onnx 보다 새것이면 → 그대로 쓴다
    if engine_path.exists() and meta_path.exists():
        meta = json.loads(meta_path.read_text())
        same = all(meta.get(k) == v for k, v in want.items())
        if same and engine_path.stat().st_mtime >= onnx_path.stat().st_mtime:
            return engine_path, False
    # ② 아니면 빌드 (시간 재기)
    build = build or build_with_trtexec
    t0 = time.perf_counter()
    made = Path(build(onnx_path, imgsz))
    # ③ 만들어진 파일을 engine_path 로 옮기고
    engine_path.parent.mkdir(parents=True, exist_ok=True)
    if made.resolve() != engine_path.resolve():
        made.replace(engine_path)
    # ④ 조건 + 빌드 시간을 .json 에 적고 돌려주기
    meta_path.write_text(json.dumps({**want, "build_sec": round(time.perf_counter() - t0, 1)}, ensure_ascii=False, indent=2))
    return engine_path, True
