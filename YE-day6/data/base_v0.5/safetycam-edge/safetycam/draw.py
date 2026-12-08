# SafetyCam Edge — 그리기 (v0.2: 클래스별 색)
import cv2

COLORS = {"person": (235, 150, 50), "helmet": (60, 200, 60), "head": (56, 56, 255)}   # (B, G, R)
DEFAULT = (56, 56, 255)
FONT = cv2.FONT_HERSHEY_SIMPLEX


def draw_detections(frame, dets, info=""):
    vis = frame.copy()
    for d in dets:
        col = COLORS.get(d.name, DEFAULT)
        x1, y1, x2, y2 = map(int, d.xyxy)
        cv2.rectangle(vis, (x1, y1), (x2, y2), col, 2)
        label = f"{d.name} {d.conf:.2f}"
        cv2.rectangle(vis, (x1, y1 - 18), (x1 + 9 * len(label), y1), col, -1)
        cv2.putText(vis, label, (x1 + 2, y1 - 5), FONT, 0.5, (255, 255, 255), 1)
    if info:
        cv2.putText(vis, info, (10, 25), FONT, 0.7, (0, 255, 255), 2)
    return vis
