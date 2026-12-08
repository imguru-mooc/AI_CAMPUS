# YE Day 4 공통 — 예제 · 빈칸 · 확인 파일이 맨 위에서 불러 씁니다 (from yecommon import *)
#   보드의 시스템 Python (python3) 에서 실행 — TensorRT · OpenCV · numpy · pandas · yaml (pip 설치 없음)
import os, sys, time, json, base64, hashlib, datetime, subprocess, importlib, shutil, re, glob, shlex, threading, zipfile, platform
from pathlib import Path
import numpy as np
import cv2
import yaml
try:
    import pandas as pd
    pd.set_option("display.width", 160)
except ImportError:                                        # sudo apt install -y python3-pandas
    pd = None

DAYDIR = Path(__file__).resolve().parent
if DAYDIR.name in ("examples", "exercises", "checks"):
    DAYDIR = DAYDIR.parent
HOME = Path.home()
WORK, DATA = HOME / "work", HOME / "safetycam-data"       # 저장소 · 큰 파일 (영상 · 엔진) 이 있는 곳
PROJ, VID = WORK / "safetycam-edge", DATA / "videos"
OUT = DAYDIR / "outputs"                                   # 예제 그림이 저장되는 곳 → http://보드IP:8000/YE-day4/outputs/
IS_JETSON = Path("/etc/nv_tegra_release").exists()
TRTEXEC = "/usr/src/tensorrt/bin/trtexec"
NAMES = ["classroom_1080p", "hallway_walk", "store_aisle", "worker_cam", "people_walk", "one_by_one", "street_mix", "store_cam", "worker_zone"]


def _prepare():
    """v0.3 저장소 · 영상이 없으면 YE-day4/data 에서 가져온다 (처음 한 번)"""
    if not (PROJ / "models" / "helmet_v0.3.pt").exists():
        z = DAYDIR / "data" / "safetycam-edge_v0.3_base.zip"
        WORK.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(z) as f:
            f.extractall(WORK)
        print("📦 기준 저장소 v0.3 을 ~/work/safetycam-edge 에 풀었습니다")
    VID.mkdir(parents=True, exist_ok=True)
    for n in NAMES:
        dst = VID / f"{n}.mp4"
        if not dst.exists():
            shutil.copy(DAYDIR / "data" / "videos" / f"{n}.mp4", dst)
    for d_ in ["outputs", "docs", "scripts"]:
        (PROJ / d_).mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)


def _parts_check():
    """GitHub 웹 업로드 한도 (파일 하나 25 MB) 때문에 자료를 zip 여러 개로 나눴다 — 모두 풀렸는지 확인"""
    pf = DAYDIR / "data" / "PARTS.txt"
    if not pf.exists():
        return
    n = int(pf.read_text().split()[0])
    miss = [k for k in range(2, n + 1) if not (DAYDIR / "data" / f"PART{k}.txt").exists()]
    if miss:
        names = " · ".join(f"{DAYDIR.name}_{k}.zip" for k in miss)
        print(f"⚠️ {names} 를 아직 풀지 않았습니다 — FileZilla 로 ~/work 에 올린 뒤:")
        print(f"   cd ~/work && for z in {DAYDIR.name}.zip {DAYDIR.name}_[0-9].zip; do unzip -oq \"$z\"; done")
        sys.exit(1)


_parts_check()
_prepare()
VIDEOS = {n: VID / f"{n}.mp4" for n in NAMES}
os.chdir(WORK)                                            # 앞으로 'safetycam-edge/...' 는 ~/work 기준
if str(PROJ) not in sys.path:
    sys.path.insert(0, str(PROJ))                         # safetycam · tools 를 바로 import


def display(x):
    """표 (DataFrame) 는 글자로, 나머지는 그대로 출력"""
    print(x.to_string() if hasattr(x, "to_string") else x)


def _font(size):
    try:
        from PIL import ImageFont
        for p in glob.glob("/usr/share/fonts/truetype/nanum/NanumGothic*.ttf") + glob.glob("/usr/share/fonts/**/NotoSansCJK*.ttc", recursive=True):
            return ImageFont.truetype(p, size)
    except Exception:
        pass
    return None


def show(imgs, titles=None, cols=2, size=6, name=None):
    """그림을 한 장으로 이어 붙여 YE-day4/outputs/ 에 저장 → PC 브라우저로 본다"""
    imgs = imgs if isinstance(imgs, (list, tuple)) else [imgs]
    titles = titles or [""] * len(imgs)
    w = int(size * 110)
    tiles = []
    for im, t in zip(imgs, titles):
        im = cv2.resize(im, (w, int(im.shape[0] * w / im.shape[1])))
        bar = np.full((34, w, 3), 255, np.uint8)
        f = _font(18)
        if f is not None and t:
            from PIL import Image, ImageDraw
            pil = Image.fromarray(bar); ImageDraw.Draw(pil).text((6, 6), t, font=f, fill=(20, 20, 20)); bar = np.array(pil)
        elif t:
            cv2.putText(bar, t.encode("ascii", "ignore").decode(), (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (20, 20, 20), 1)
        tiles.append(np.vstack([bar, im]))
    h = max(t.shape[0] for t in tiles)
    tiles = [np.vstack([t, np.full((h - t.shape[0], w, 3), 255, np.uint8)]) for t in tiles]
    while len(tiles) % cols:
        tiles.append(np.full((h, w, 3), 255, np.uint8))
    grid = np.vstack([np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)])
    name = name or Path(sys.argv[0]).stem
    p = OUT / f"{name}.jpg"
    cv2.imwrite(str(p), grid, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if titles and not _font(18):
        print("그림 제목:", " | ".join(titles))
    print(f"🖼 그림 저장: {p}  →  PC 브라우저 http://보드IP:8000/YE-day4/outputs/{p.name}")
    return p


def load(modname):
    importlib.invalidate_caches()
    return importlib.reload(sys.modules[modname]) if modname in sys.modules else importlib.import_module(modname)


def get_frame(video_path, index):                         # Day 1 직접 구현 1-1
    cap = cv2.VideoCapture(str(video_path)); cap.set(cv2.CAP_PROP_POS_FRAMES, index); ok, frame = cap.read(); cap.release()
    if not ok:
        raise ValueError(f"{index}번 프레임을 읽지 못했습니다")
    return frame


def sh(cmd):
    """터미널 명령을 실행해 출력 글자를 돌려준다 (실패하면 빈 글자)"""
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception:
        return ""


_STREAMS = {}
def start_stream(video, name="cam1"):
    """ffmpeg 로 영상을 반복 재생하며 MediaMTX (rtsp://localhost:8554) 에 보낸다 — 5교시. MediaMTX 는 다른 PuTTY 창에서 먼저 실행"""
    stop_stream(name)
    _STREAMS[name] = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-re", "-stream_loop", "-1", "-i", str(video), "-c", "copy", "-f", "rtsp", f"rtsp://localhost:8554/{name}"])
    time.sleep(1.5)
    return f"rtsp://localhost:8554/{name}"


def stop_stream(name="cam1"):
    p = _STREAMS.pop(name, None)
    if p is not None:
        p.terminate(); p.wait()


def check_blanks(path):
    """빈칸 파일에 ____ 가 남아 있으면 알려 주고 멈춘다"""
    src = Path(path).read_text().split("# ── ✅ 확인")[0]
    n = sum(l.split("#")[0].count("____") for l in src.splitlines() if "check_blanks" not in l)
    if n:
        print(f"✏️ 아직 채우지 않은 빈칸 ____ 이 {n}개 있습니다 → vi {Path(path).relative_to(DAYDIR)} 로 열어 채우세요 (막히면 안내 페이지의 💡 힌트)")
        sys.exit(1)
