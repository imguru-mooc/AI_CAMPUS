# ▶ 예제 5A — 5교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex5a.py
from yecommon import *
PLAY = DATA / "playlist"
PLAY.mkdir(exist_ok=True)
for i, n in enumerate(["people_walk", "one_by_one", "street_mix"], 1):
    dst = PLAY / f"{i:02d}_{n}.mp4"
    if not dst.exists():
        os.symlink(VIDEOS[n], dst)                                 # 복사 대신 바로가기 (저장 공간 절약)
vs = load("safetycam.video_source")
fs = vs.FolderSource(PLAY, realtime=False, loop=False)
count = {}                                                         # 파일 이름 → 읽은 프레임 수
while True:
    ok, frame = fs.read()
    if not ok:
        break
    count[fs.current] = count.get(fs.current, 0) + 1
print("폴더:", [p.name for p in fs.files])
print("파일별로 읽은 프레임:", count, "| 합계", sum(count.values()))
