# SafetyCam Edge — 영상 입력 (v0.4)
import time
from pathlib import Path
import cv2


class VideoSource:
    """영상 파일 → 프레임. realtime=True 면 카메라처럼 원래 속도로 흘러가고, 늦으면 프레임을 건너뛴다"""

    def __init__(self, path, realtime=False, loop=False):
        self.path = str(path)
        self.cap = cv2.VideoCapture(self.path)
        if not self.cap.isOpened():
            raise FileNotFoundError(f"영상을 열 수 없습니다: {self.path}")
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.realtime, self.loop = realtime, loop
        self.index = -1          # 마지막으로 돌려준 프레임 번호
        self.dropped = 0         # 건너뛴 프레임 수 (realtime 일 때만 생김)
        self.t0 = None           # 첫 read() 시각 — '카메라가 켜진 시각'

    def _rewind(self):
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        self.index = -1
        self.t0 = time.perf_counter()

    def read(self):
        if not self.realtime:                                      # 파일 모드 — 다음 프레임을 바로
            ok, frame = self.cap.read()
            if not ok and self.loop:
                self._rewind(); ok, frame = self.cap.read()
            if ok:
                self.index += 1
            return ok, frame
        # ① 처음 부르면 시계 시작
        if self.t0 is None:
            self.t0 = time.perf_counter()
        # ② 지금 카메라라면 몇 번째 프레임이 나올 차례인가
        target = int((time.perf_counter() - self.t0) * self.fps)
        if target <= self.index:                                   # 너무 빨리 왔다 → 다음 프레임 시각까지 기다림
            time.sleep((self.index + 1) / self.fps - (time.perf_counter() - self.t0))
            target = self.index + 1
        if self.frame_count and target >= self.frame_count:        # 영상 끝을 넘음
            if not self.loop:
                return False, None
            self._rewind(); target = 0
        # ③ 늦어서 지나간 프레임은 grab() 으로 건너뛰고 dropped 에 더함
        skip = target - self.index - 1
        for _ in range(skip):
            self.cap.grab()
        self.dropped += skip
        # ④ 이번 프레임을 읽고 index 갱신
        ok, frame = self.cap.read()
        if ok:
            self.index = target
        return ok, frame

    def release(self):
        self.cap.release()


# ── FolderSource (v0.4 · 5교시) ──
class FolderSource:
    """폴더 안의 mp4 를 이름 순서로 차례차례 — 마지막 다음엔 처음으로 (loop)"""

    def __init__(self, folder, realtime=False, loop=True):
        self.files = sorted(Path(folder).glob("*.mp4"))
        if not self.files:
            raise FileNotFoundError(f"mp4 가 없습니다: {folder}")
        self.realtime, self.loop, self.k = realtime, loop, 0
        self.dropped_before = 0                                    # 앞 영상들에서 건너뛴 수
        self.src = VideoSource(self.files[0], realtime=realtime)

    @property
    def fps(self):
        return self.src.fps

    @property
    def dropped(self):
        return self.dropped_before + self.src.dropped

    @property
    def current(self):                                             # 지금 읽는 파일 이름
        return self.files[self.k].name

    def read(self):
        ok, frame = self.src.read()
        while not ok:                                              # 지금 파일이 끝났다 → 다음 파일
            if self.k + 1 >= len(self.files) and not self.loop:
                return False, None
            self.dropped_before += self.src.dropped
            self.src.release()
            self.k = (self.k + 1) % len(self.files)
            self.src = VideoSource(self.files[self.k], realtime=self.realtime)
            ok, frame = self.src.read()
        return ok, frame

    def release(self):
        self.src.release()
# ── end FolderSource ──


# ── StreamSource (v0.4 · 5교시) ──
class StreamSource:
    """RTSP 스트림 — 이미 '실시간' 이므로 기다림 · 건너뛰기가 없다. 끊기면 다시 연결한다"""

    def __init__(self, url, retry_sec=2.0, max_retries=5, timeout_ms=3000):
        self.url, self.retry_sec, self.max_retries, self.timeout_ms = url, retry_sec, max_retries, timeout_ms
        self.reconnects, self.dropped, self.index = 0, 0, -1
        self.cap = self._open()
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0

    def _open(self):
        cap = cv2.VideoCapture(self.url, cv2.CAP_FFMPEG,
                               [cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, self.timeout_ms, cv2.CAP_PROP_READ_TIMEOUT_MSEC, self.timeout_ms])
        if not cap.isOpened() and any("GStreamer" in l and "YES" in l for l in cv2.getBuildInformation().splitlines()):   # FFmpeg 가 없는 OpenCV 면
            cap = cv2.VideoCapture(f"rtspsrc location={self.url} latency=200 ! decodebin ! videoconvert ! appsink drop=true max-buffers=2", cv2.CAP_GSTREAMER)
        return cap

    def read(self):
        ok, frame = self.cap.read()
        tries = 0
        # ① 읽기에 실패하면 → ② 닫고 retry_sec 기다린 뒤 다시 열기 → ③ max_retries 번까지
        while not ok and tries < self.max_retries:
            self.cap.release()
            time.sleep(self.retry_sec)
            self.cap = self._open()
            tries += 1
            ok, frame = self.cap.read()
            if ok:
                self.reconnects += 1
        # ④ 성공하면 index 를 올리고 돌려주기
        if ok:
            self.index += 1
        return ok, frame

    def release(self):
        self.cap.release()
# ── end StreamSource ──


# ── open_source (v0.4 · 5교시) ──
def open_source(cfg):
    """config.yaml 의 source 설정 → 입력 객체 하나 (file · folder · rtsp)"""
    path = str(cfg["path"])
    if path.startswith("rtsp://"):
        return StreamSource(path, retry_sec=cfg.get("retry_sec", 2.0), max_retries=cfg.get("max_retries", 5))
    if Path(path).is_dir():
        return FolderSource(path, realtime=cfg.get("realtime", False), loop=cfg.get("loop", True))
    return VideoSource(path, realtime=cfg.get("realtime", False), loop=cfg.get("loop", False))
# ── end open_source ──
