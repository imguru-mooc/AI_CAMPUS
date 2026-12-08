# SafetyCam Edge — INT8 보정기: 보정 사진을 한 장씩 GPU 에 올려 TensorRT 에 넘긴다 (v0.5 · 3교시)
import ctypes
from pathlib import Path
import cv2
import numpy as np
import tensorrt as trt
from .trt_runtime import cudart, check, H2D
from .detector import letterbox

cudart.cudaMemcpy.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int]   # 기다리는 복사


class Int8Calibrator(trt.IInt8EntropyCalibrator2):
    """deploy/calib/*.jpg → 한 장씩 (1, 3, S, S) float32 를 GPU 에 → TensorRT 가 층마다 값의 범위를 잰다"""

    def __init__(self, folder, imgsz=640, cache="models/helmet_v0.3_640_int8.calib", limit=None):
        trt.IInt8EntropyCalibrator2.__init__(self)                 # 부모 클래스 준비 (꼭 필요)
        self.files = sorted(Path(folder).glob("*.jpg"))[:limit]
        if not self.files:
            raise FileNotFoundError(f"보정 사진이 없습니다: {folder}")
        self.imgsz, self.cache, self.i = imgsz, Path(cache), 0
        self.host = np.zeros((1, 3, imgsz, imgsz), np.float32)     # CPU 쪽 한 장
        self.dev = ctypes.c_void_p()
        check(cudart.cudaMalloc(ctypes.byref(self.dev), self.host.nbytes))   # GPU 쪽 한 장 (처음 한 번)

    def get_batch_size(self):
        return 1

    def get_batch(self, names):
        """다음 사진 한 장을 GPU 에 올리고 [GPU 주소] 를 돌려준다. 다 썼으면 None"""
        # ① 사진을 다 썼으면 None — TensorRT 가 보정을 끝낸다
        if self.i >= len(self.files):
            return None
        # ② 읽기 → letterbox → RGB · CHW · 0 ~ 1 (Detector 의 전처리와 똑같이)
        img, _, _, _ = letterbox(cv2.imread(str(self.files[self.i])), self.imgsz)
        self.host[0] = img[:, :, ::-1].transpose(2, 0, 1) / 255.0
        # ③ CPU → GPU 복사 (끝날 때까지 기다리는 cudaMemcpy)
        check(cudart.cudaMemcpy(self.dev, self.host.ctypes.data, self.host.nbytes, H2D))
        # ④ 다음 번호로 넘기고, 입력이 하나뿐이라 주소 하나짜리 목록
        self.i += 1
        if self.i % 20 == 0:
            print(f"  보정 사진 {self.i} / {len(self.files)}")
        return [int(self.dev.value)]

    def read_calibration_cache(self):
        """전에 잰 범위 (.calib) 가 있으면 그것을 — 다음 빌드는 사진을 다시 넣지 않는다"""
        return self.cache.read_bytes() if self.cache.exists() else None

    def write_calibration_cache(self, cache):
        self.cache.parent.mkdir(parents=True, exist_ok=True)
        self.cache.write_bytes(bytes(cache))
