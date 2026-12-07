# ✅ 직접 구현 3-1 확인 — python3 ye.py check 3
from yecommon import *
# 보정 사진 3장으로 시험 (보드에서만) — GPU 에 올린 값을 다시 꺼내 Detector 전처리와 비교
cb, dt, rt = load("safetycam.calib"), load("safetycam.detector"), load("safetycam.trt_runtime")
cache = OUT / "_check3.calib"
cache.unlink(missing_ok=True)
cal = cb.Int8Calibrator(PROJ / "deploy" / "calib", 640, cache=cache, limit=3)
assert cal.get_batch_size() == 1 and cal.read_calibration_cache() is None
back = np.zeros((1, 3, 640, 640), np.float32)
for k in range(3):
    ptrs = cal.get_batch(["images"])
    assert isinstance(ptrs, list) and len(ptrs) == 1 and isinstance(ptrs[0], int), f"{k + 1}번째: [GPU 주소] (int 하나짜리 목록) 를 돌려줘야 합니다 — 지금 {ptrs!r}"
    rt.check(rt.cudart.cudaMemcpy(back.ctypes.data, ptrs[0], back.nbytes, rt.D2H))      # GPU → CPU 로 꺼내 보기
    lb, _, _, _ = dt.letterbox(cv2.imread(str(cal.files[k])), 640)
    want = lb[:, :, ::-1].transpose(2, 0, 1)[None].astype(np.float32) / 255.0            # Day 4 Detector 의 전처리
    err = float(np.abs(back - want).max())
    print(f"사진 {k + 1} {cal.files[k].name}: GPU 값 범위 {back.min():.2f} ~ {back.max():.2f} · Detector 전처리와 최대 차이 {err:.6f}")
    assert back.max() <= 1.0 + 1e-6, "② 0 ~ 1 로 (÷ 255)"
    assert err < 1e-5, "② GPU 의 값이 Detector 전처리와 다릅니다 — RGB 순서 ([:, :, ::-1]) · CHW (transpose(2, 0, 1)) 확인"
assert cal.get_batch(["images"]) is None, "① 사진을 다 쓰면 None 을 돌려줘야 합니다"
assert cal.i == 3, "④ 한 장마다 self.i 를 1 씩"
cal.write_calibration_cache(b"TRT-TEST"); assert cal.read_calibration_cache() == b"TRT-TEST"
cache.unlink(missing_ok=True)
print("✅ safetycam/calib.py (Int8Calibrator.get_batch) 완성")
