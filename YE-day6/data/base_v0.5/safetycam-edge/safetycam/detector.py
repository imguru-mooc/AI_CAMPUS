# SafetyCam Edge — 탐지 모듈 (v0.5: 두 가지 출력 모양 · 정밀도별 엔진 — 전처리 → 엔진 → 후처리)
from dataclasses import dataclass
from pathlib import Path
import numpy as np
from .postprocess import letterbox as _letterbox, to_blob, decode_end2end, decode_raw

NAMES = {0: "person", 1: "helmet", 2: "head"}          # Day 2 클래스 (deploy/data.yaml 과 같음)


@dataclass(frozen=True)
class Detection:
    xyxy: tuple      # (x1, y1, x2, y2) 픽셀
    cls: int         # 클래스 번호
    name: str        # 클래스 이름
    conf: float      # 점수 0 ~ 1

    @property
    def wh(self):                       # (너비, 높이)
        x1, y1, x2, y2 = self.xyxy
        return (x2 - x1, y2 - y1)

    @property
    def foot(self):                     # 발 위치 = 아래쪽 가운데
        x1, y1, x2, y2 = self.xyxy
        return ((x1 + x2) / 2, y2)


def letterbox(img, size=640):
    """Day 4 와 같은 모양 → (그림, 배율 r, 왼쪽 여백 px, 위 여백 py) — 보정기 (calib.py) 도 이것을 쓴다"""
    out, r, (px, py) = _letterbox(img, size)
    return out, r, px, py


def _int8_needs_calib(onnx_path, imgsz):
    raise RuntimeError("INT8 엔진은 보정이 필요해 따로 만듭니다: python3 -m tools.build_engine --precision int8")


class Detector:
    """프레임 → list[Detection]. 엔진 출력이 (1, 300, 6) 이면 NMS-free, (1, 4+클래스, N) 이면 one-to-many + NMS"""

    def __init__(self, model_path, conf=0.25, classes=None, imgsz=640, source_onnx=None, names=None, precision=None, iou=0.7, **_):
        if source_onnx:                                    # 엔진이 없거나 조건이 다르면 빌드 (Day 4 캐시 규칙)
            from .engine_cache import ensure_engine
            build, extra = None, None                      # precision 이 없으면 Day 4 처럼 trtexec (FP32)
            if precision in ("fp32", "fp16"):
                from tools.build_engine import build_engine           # 1교시 — Builder API
                build = lambda o, s: build_engine(o, model_path, precision)
            elif precision == "int8":
                build = _int8_needs_calib
            if precision:
                extra = {"precision": precision}
            model_path, built = ensure_engine(model_path, source_onnx, imgsz, build=build, extra=extra)
            print(f"{'🔨 새로 빌드' if built else '♻️ 캐시 사용'}: {model_path}")
        from .trt_runtime import TRTModel
        self.model = TRTModel(str(model_path))             # 엔진은 한 번만 불러온다
        self.imgsz = int(self.model.inputs[0]["shape"][-1])           # 입력 크기는 엔진에서 읽는다 (640 · 480)
        self.end2end = self.model.outputs[0]["shape"][-1] == 6         # (1, 300, 6) 인가
        self.model_path, self.conf, self.iou, self.precision = str(model_path), conf, iou, precision
        self.classes = list(classes) if classes is not None else None
        self.names = names or NAMES
        self.backend = Path(self.model_path).suffix[1:]    # engine

    def preprocess(self, frame):
        """BGR 프레임 → (1, 3, S, S) float32 0 ~ 1 + 되돌리기 정보 (r, (px, py))"""
        img, r, pad = _letterbox(frame, self.imgsz)
        return to_blob(img), (r, pad)

    def postprocess(self, out, info, shape):
        """엔진 출력 → Detection 목록 — 출력 모양에 따라 두 가지 후처리 (5교시)"""
        r, pad = info
        if self.end2end:
            boxes, scores, cls = decode_end2end(out, self.conf, r, pad, self.classes)
        else:
            boxes, scores, cls = decode_raw(out, self.conf, r, pad, self.iou, self.classes)
        h, w = shape[:2]
        boxes = np.clip(boxes, 0, [w, h, w, h])
        return [Detection(tuple(float(v) for v in b), int(c), self.names.get(int(c), str(c)), float(s))
                for b, s, c in zip(boxes, scores, cls)]

    def detect(self, frame):
        x, info = self.preprocess(frame)                   # ① 전처리
        out = self.model(x)[0]                             # ② 엔진
        return self.postprocess(out, info, frame.shape)    # ③ 후처리
