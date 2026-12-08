# ✅ 직접 구현 4-1 확인 — python3 ye.py check 4
from yecommon import *
# ✅ 확인 — 처리 시간을 sleep 으로 흉내 내며 3초씩 (실행 예 — 개발 PC · 보드마다 조금씩 다름)
vs = load("safetycam.video_source")
rows = []
for work_ms in [0, 20, 50, 80]:
    src = vs.VideoSource(VIDEOS["worker_cam"], realtime=True)
    t0, used, idx = time.perf_counter(), 0, []
    while time.perf_counter() - t0 < 3:
        ok, frame = src.read()
        assert ok and frame is not None, "realtime read() 가 프레임을 돌려주지 않습니다"
        used += 1; idx.append(src.index)
        time.sleep(work_ms / 1000)                     # ← 탐지 대신 '일하는 척'
    src.release()
    rows.append({"처리 ms": work_ms, "사용": used, "건너뜀": src.dropped, "마지막 번호": src.index, "앞 10개 번호": idx[:10]})
res4 = pd.DataFrame(rows).set_index("처리 ms")
display(res4)
assert all(b > a for a, b in zip(idx, idx[1:])), "index 는 계속 커져야 합니다"
assert res4.loc[0, "건너뜀"] == 0, "일이 없으면 건너뛰지 않아야 합니다"
assert res4.loc[80, "건너뜀"] > res4.loc[80, "사용"], "80 ms 면 절반 넘게 건너뛰어야 합니다"
assert abs(res4.loc[0, "마지막 번호"] - 3 * 30) <= 3, "3초면 약 90번째 프레임까지 — 원래 속도로 흘러야 합니다"
f_ = vs.VideoSource(VIDEOS["worker_cam"]); n_ = 0
while f_.read()[0]: n_ += 1
assert n_ == f_.frame_count and f_.dropped == 0, "파일 모드는 모든 프레임"
print(f"파일 모드: {n_} 프레임 모두 · 건너뜀 0")
print("✅ safetycam/video_source.py (VideoSource) 완성")
