# SafetyCam Edge — 라벨 검증 도구
from pathlib import Path
import cv2

COLORS = [(255, 160, 60), (60, 200, 60), (60, 60, 255), (0, 200, 255), (200, 80, 200), (255, 255, 0)]


def draw_labels(img, label_path, names):
    vis = img.copy()
    H, W = img.shape[:2]
    # ② 줄마다 (빈 줄은 건너뛰기)
    for line in Path(label_path).read_text().splitlines():
        if not line.strip():
            continue
        # ③ 값 나누기 · 형 바꾸기
        c, cx, cy, w, h = line.split()
        c = int(c); cx, cy, w, h = float(cx), float(cy), float(w), float(h)
        # ④ 픽셀 상자 계산 (빈칸 2)
        x1, y1 = (cx - w / 2) * W, (cy - h / 2) * H
        x2, y2 = (cx + w / 2) * W, (cy + h / 2) * H
        # ⑤ 사각형 · 이름 그리기 (col = COLORS[c % len(COLORS)])
        col = COLORS[c % len(COLORS)]
        cv2.rectangle(vis, (int(x1), int(y1)), (int(x2), int(y2)), col, 3)
        cv2.putText(vis, names[c], (int(x1), int(y1) - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.9, col, 2)
    # ⑥ 돌려주기
    return vis
