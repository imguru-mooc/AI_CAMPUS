# SafetyCam Edge — 영상에서 학습 프레임 고르기
from pathlib import Path
import cv2
import numpy as np


def small_gray(frame):
    return cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (96, 54)).astype(np.float32)


def extract_frames(video, out_dir, every=10, min_diff=4.0):
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(str(video))
    saved, prev, i = [], None, -1
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        i += 1
        # ① 간격: every 의 배수가 아니면 건너뛰기
        if i % every:
            continue
        # ② 비슷함: small_gray 로 바꾸고, prev 와의 평균 차이가 min_diff 미만이면 건너뛰기
        s = small_gray(frame)
        if prev is not None and np.abs(s - prev).mean() < min_diff:
            continue
        # ③ 저장: 파일 이름에 프레임 번호, saved 에 추가, prev 갱신
        path = out_dir / f"{Path(video).stem}_{i:04d}.jpg"
        cv2.imwrite(str(path), frame)
        saved.append(path)
        prev = s
    cap.release()
    return saved
