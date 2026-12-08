# SafetyCam Edge — 전처리 · 후처리 (v0.5 · numpy · OpenCV 만) — 두 가지 출력 (NMS-free · one-to-many)
import cv2
import numpy as np


def letterbox(img, new=640, color=(114, 114, 114)):
    """비율을 지키며 new × new 로 — 남는 곳은 회색 띠 → (그림, 배율 r, (왼쪽 여백, 위 여백))"""
    h, w = img.shape[:2]
    r = min(new / h, new / w)
    nh, nw = round(h * r), round(w * r)
    resized = cv2.resize(img, (nw, nh))
    top, left = (new - nh) // 2, (new - nw) // 2
    out = cv2.copyMakeBorder(resized, top, new - nh - top, left, new - nw - left, cv2.BORDER_CONSTANT, value=color)
    return out, r, (left, top)


def to_blob(img640):
    """BGR HWC 0~255 → RGB CHW 0~1, 배치 축 → (1, 3, H, W) float32"""
    return np.ascontiguousarray(img640[..., ::-1].transpose(2, 0, 1)[None], dtype=np.float32) / 255.0


def unletterbox(boxes, r, pad):
    """640 좌표 → 원본 좌표"""
    left, top = pad
    return (boxes - np.array([left, top, left, top], dtype=np.float32)) / r


def decode_end2end(out, conf, r, pad, classes=None):
    """NMS-free 출력 (1, 300, 6) = [x1, y1, x2, y2, score, cls] → (상자 N×4 원본 좌표, 점수, 클래스)"""
    p = out[0]
    keep = p[:, 4] >= conf
    if classes is not None:
        keep &= np.isin(p[:, 5].astype(int), classes)
    p = p[keep]
    return unletterbox(p[:, :4], r, pad), p[:, 4], p[:, 5].astype(int)


def nms(boxes, scores, iou=0.7, max_det=300):
    """점수 높은 순으로, 이미 고른 상자와 IoU 가 iou 이상이면 버린다 → 남길 번호 (많아야 max_det 개)"""
    order, keep = np.argsort(-scores), []
    while len(order) and len(keep) < max_det:
        i = order[0]; keep.append(i)
        xx1 = np.maximum(boxes[i, 0], boxes[order[1:], 0]); yy1 = np.maximum(boxes[i, 1], boxes[order[1:], 1])
        xx2 = np.minimum(boxes[i, 2], boxes[order[1:], 2]); yy2 = np.minimum(boxes[i, 3], boxes[order[1:], 3])
        inter = np.clip(xx2 - xx1, 0, None) * np.clip(yy2 - yy1, 0, None)
        area = lambda b: (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])
        u = area(boxes[[i]]) + area(boxes[order[1:]]) - inter
        order = order[1:][inter / np.maximum(u, 1e-9) < iou]
    return np.array(keep, dtype=int)


def decode_raw(out, conf, r, pad, iou=0.7, classes=None):
    """one-to-many 출력 (1, 4 + 클래스 수, 8400) → 점수 거르기 → 클래스별 NMS → (상자, 점수, 클래스)"""
    # ① (8400, 4 + nc) 로 돌리고 클래스 점수 중 가장 큰 것
    p = out[0].T
    scores, cls = p[:, 4:].max(1), p[:, 4:].argmax(1)
    # ② conf · classes 로 거르기
    keep = scores >= conf
    if classes is not None:
        keep &= np.isin(cls, classes)
    p, scores, cls = p[keep], scores[keep], cls[keep]
    # ③ cx, cy, w, h → x1, y1, x2, y2
    cx, cy, w, h = p[:, 0], p[:, 1], p[:, 2], p[:, 3]
    boxes = np.stack([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 1)
    # ④ 클래스별 NMS — 클래스마다 상자를 멀리 떨어뜨려 한 번에 (offset)
    k = nms(boxes + cls[:, None] * 4096.0, scores, iou)
    return unletterbox(boxes[k], r, pad), scores[k], cls[k]
