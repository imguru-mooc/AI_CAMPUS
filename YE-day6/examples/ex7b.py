# ▶ 예제 7-B — 7교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex7b.py (먼저 위의 replay)
from yecommon import *
ev_s = pd.read_csv(POUT / "events_store.csv")
display(ev_s)
show([get_frame(POUT / "v06_store_replay.mp4", 380)], ["v0.6 결과 영상 380번째 프레임 (replay)"], cols=1, size=9)
