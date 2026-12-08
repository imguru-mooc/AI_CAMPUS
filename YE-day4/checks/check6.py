# ✅ 직접 구현 6-1 확인 — python3 ye.py check 6
from yecommon import *
# 가짜 탐지기 (50 ms) 로 store_cam 60장 (실행 예 — 보드에서도 비슷)
class SlowDetector:                                  # 빈칸 6 의 가짜 탐지기
    backend = "fake"
    def __init__(self, ms):
        self.ms = ms
    def detect(self, frame):
        time.sleep(self.ms / 1000)
        return []

app = load("safetycam.app"); timer_mod = load("safetycam.timer")
src = load("safetycam.video_source").VideoSource(VIDEOS["store_cam"], realtime=True)
tm = timer_mod.StageTimer()
log6 = app.run_stream(src, SlowDetector(50), PROJ / "outputs" / "d4_p6_fake.mp4", max_frames=60, timer=tm, backend="fake")
src.release()
display(pd.DataFrame(log6).tail(3))
display(tm.summary().round(1))
assert len(log6) == 60 and set(log6[0]) == {"frame", "people", "fps", "dropped"}
assert 12 < log6[-1]["fps"] < 22 and log6[-1]["dropped"] > 15
assert all(k in tm.records for k in ["read", "detect", "draw", "write"]), "타이머 이름 4개 (read · detect · draw · write)"
assert (PROJ / "outputs" / "d4_p6_fake.mp4").stat().st_size > 10000
show(get_frame(PROJ / "outputs" / "d4_p6_fake.mp4", 59), ["저장된 영상의 마지막 프레임 — 왼쪽 위 상태 글자"], cols=1, size=7)
print("✅ safetycam/app.py (run_stream · main) 완성")
