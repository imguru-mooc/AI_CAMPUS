# ✅ 직접 구현 5-1 확인 — python3 ye.py check 5
from yecommon import *
# 스트림을 보내다가 끊고 4초 뒤 다시 보낸다 (MediaMTX 가 PuTTY 창 ③ 에서 돌고 있어야 함)
vs = load("safetycam.video_source")
url = start_stream(VIDEOS["one_by_one"], "cam1")
src = vs.StreamSource(url, retry_sec=1, max_retries=6)
t0, events = time.perf_counter(), []
for i in range(30):
    ok, frame = src.read(); events.append((round(time.perf_counter() - t0, 2), ok))
assert ok and frame is not None, "스트림을 받지 못했습니다 — MediaMTX 가 켜져 있나요?"
print(f"받음: {frame.shape[1]}×{frame.shape[0]} · {src.fps:.0f} FPS · 30장 OK")
stop_stream("cam1"); t_cut = time.perf_counter() - t0                                    # 카메라 끊김!
threading.Timer(4, lambda: start_stream(VIDEOS["one_by_one"], "cam1")).start()          # 4초 뒤 다시 켬
for i in range(90):
    ok, frame = src.read(); events.append((round(time.perf_counter() - t0, 2), ok))
stop_stream("cam1"); src.release()
gaps = [(t, round(t - events[k - 1][0], 1)) for k, (t, _) in enumerate(events) if k and t - events[k - 1][0] > 0.5]
print(f"{t_cut:.1f}초에 끊음 → 멈춘 구간 (시각, 길이 초): {gaps} · 다시 연결 {src.reconnects}회 · 마지막 번호 {src.index}")
assert src.reconnects >= 1, "다시 연결하지 못했습니다"
assert all(ok for _, ok in events[-10:]), "다시 연결한 뒤에도 계속 받아야 합니다"
print("✅ safetycam/video_source.py (StreamSource) 완성")
