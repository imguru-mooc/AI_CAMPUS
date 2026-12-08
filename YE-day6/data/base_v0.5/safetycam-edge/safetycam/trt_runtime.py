# SafetyCam Edge — TensorRT 엔진 실행기 (v0.4) — PyTorch · Ultralytics 없이 TensorRT + CUDA 런타임만
#   python3 -m safetycam.trt_runtime models/helmet_v0.3.engine   → 입출력 정보 + 추론 시간
import ctypes, sys, time
import numpy as np
import tensorrt as trt


def _load_cudart():
    """CUDA 런타임 라이브러리를 연다 — 필요한 함수 몇 개만 ctypes 로 직접 부른다 (pip 설치 없음)"""
    for name in ("libcudart.so", "libcudart.so.12", "/usr/local/cuda/lib64/libcudart.so"):
        try:
            return ctypes.CDLL(name)
        except OSError:
            pass
    raise OSError("libcudart.so 를 찾지 못했습니다 — ls /usr/local/cuda/lib64/libcudart* 확인")


cudart = _load_cudart()
cudart.cudaMalloc.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_size_t]
cudart.cudaMemcpyAsync.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_void_p]
cudart.cudaStreamCreate.argtypes = [ctypes.POINTER(ctypes.c_void_p)]
cudart.cudaStreamSynchronize.argtypes = [ctypes.c_void_p]
cudart.cudaGetErrorString.argtypes = [ctypes.c_int]
cudart.cudaGetErrorString.restype = ctypes.c_char_p
H2D, D2H = 1, 2                                   # 복사 방향: CPU → GPU, GPU → CPU


def check(err):
    """CUDA 함수가 돌려준 오류 번호 (0 = 성공) 를 확인한다"""
    if err != 0:
        raise RuntimeError("CUDA 오류: " + cudart.cudaGetErrorString(err).decode())


class TRTModel:
    """엔진 파일 하나 → model(x) 로 추론. 입력 · 출력 버퍼는 처음에 한 번만 만든다"""

    def __init__(self, engine_path):
        logger = trt.Logger(trt.Logger.WARNING)
        with open(engine_path, "rb") as f:                                   # 0 엔진 읽기
            self.engine = trt.Runtime(logger).deserialize_cuda_engine(f.read())
        if self.engine is None:
            raise RuntimeError(f"엔진을 읽지 못했습니다: {engine_path} — 이 보드의 trtexec 로 다시 만드세요")
        self.ctx = self.engine.create_execution_context()
        self.stream = ctypes.c_void_p()
        check(cudart.cudaStreamCreate(ctypes.byref(self.stream)))           # GPU 작업 줄
        self.inputs, self.outputs = [], []
        for i in range(self.engine.num_io_tensors):
            name = self.engine.get_tensor_name(i)
            shape = tuple(self.engine.get_tensor_shape(name))
            dtype = np.dtype(trt.nptype(self.engine.get_tensor_dtype(name)))
            host = np.empty(shape, dtype=dtype)                              # CPU 쪽 배열
            dev = ctypes.c_void_p()
            check(cudart.cudaMalloc(ctypes.byref(dev), host.nbytes))         # ① GPU 메모리
            self.ctx.set_tensor_address(name, dev.value)                     # ② 엔진에 주소 알려 주기
            t = {"name": name, "shape": shape, "dtype": dtype, "host": host, "dev": dev}
            (self.inputs if self.engine.get_tensor_mode(name) == trt.TensorIOMode.INPUT else self.outputs).append(t)

    def __call__(self, x):
        """x: 입력 배열 (1, 3, 640, 640) float32 → 출력 배열 목록 [(1, 300, 6)]"""
        inp = self.inputs[0]
        x = np.ascontiguousarray(x, dtype=inp["dtype"])
        # ① 입력: CPU → GPU 복사
        check(cudart.cudaMemcpyAsync(inp["dev"], x.ctypes.data, x.nbytes, H2D, self.stream))
        # ② 실행 (실패하면 RuntimeError)
        if not self.ctx.execute_async_v3(self.stream.value):
            raise RuntimeError("추론 실패")
        # ③ 출력: GPU → CPU 복사 (출력마다)
        for o in self.outputs:
            check(cudart.cudaMemcpyAsync(o["host"].ctypes.data, o["dev"], o["host"].nbytes, D2H, self.stream))
        # ④ 끝날 때까지 기다리고, 출력 배열의 복사본 목록을 돌려주기
        check(cudart.cudaStreamSynchronize(self.stream))
        return [o["host"].copy() for o in self.outputs]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "models/helmet_v0.3.engine"
    model = TRTModel(path)
    print(f"엔진 {path}  (TensorRT {trt.__version__})")
    for t in model.inputs + model.outputs:
        print(f"  {'입력' if t in model.inputs else '출력'}  {t['name']:8s} {t['shape']}  {t['dtype']}")
    x = np.random.rand(*model.inputs[0]["shape"]).astype(np.float32)
    for _ in range(10):                                                      # warm-up
        model(x)
    n, t0 = 100, time.perf_counter()
    for _ in range(n):
        model(x)
    ms = (time.perf_counter() - t0) / n * 1000
    print(f"추론 {ms:.2f} ms ≈ {1000 / ms:.0f} FPS (복사 포함 · 전처리/후처리 제외, {n}회 평균)")


if __name__ == "__main__":
    main()
