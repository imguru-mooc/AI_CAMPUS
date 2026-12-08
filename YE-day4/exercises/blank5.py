# ✏️ 빈칸 채우기 5 — config 로 입력 고르기 — open_source
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank5.py
from yecommon import *
check_blanks(__file__)
vs = load("safetycam.video_source")       # 4교시 VideoSource + 예제 5-A FolderSource
PLAY = DATA / "playlist"                  # 예제 5-A 가 만든 영상 3개 폴더

def open_source(cfg):
    path = str(cfg["path"])
    if path.____("rtsp://"):                                       # ① rtsp:// 로 시작하면 스트림
        return "StreamSource"                                      #    (직접 구현 5-1 에서 진짜로 바꿈)
    if Path(path).____():                                          # ② 폴더면
        return vs.FolderSource(path, realtime=cfg.get("realtime", False), loop=cfg.get("loop", True))
    return vs.____(path, realtime=cfg.get("realtime", False), loop=cfg.get("loop", False))   # ③ 그 밖에는 파일 하나

for c in [{"path": "rtsp://localhost:8554/cam1"}, {"path": str(PLAY)}, {"path": str(VIDEOS["one_by_one"]), "realtime": True}]:
    s_ = open_source(c)
    print(f"{c['path'][-40:]:>40s} → {s_ if isinstance(s_, str) else type(s_).__name__}")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert open_source({"path": "rtsp://x/cam"}) == "StreamSource"
assert type(open_source({"path": str(PLAY)})).__name__ == "FolderSource"
one = open_source({"path": str(VIDEOS["one_by_one"]), "realtime": True})
assert type(one).__name__ == "VideoSource" and one.realtime
print("✅ 통과")
print('💡 정리: 입력 종류를 고르는 일은 open_source 한 곳에서만 — 나머지 코드는 read() · fps · dropped 만 안다.')
