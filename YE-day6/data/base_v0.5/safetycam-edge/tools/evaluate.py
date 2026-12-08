# SafetyCam Edge — 정확도 평가 (numpy 만): helmet3 val → 클래스별 P · R · AP50 · AP50-95
#   Ultralytics val 과 같은 계산 (IoU 0.50 ~ 0.95 열 단계 · 101점 보간 AP · conf 0.001) — 보드에 Ultralytics 가 없어도 된다
import time
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

IOUV = np.linspace(0.5, 0.95, 10)                    # 0.50, 0.55, … 0.95 — mAP50-95 의 열 단계


def load_labels(txt, w, h):
    """YOLO 라벨 (cls cx cy bw bh, 0 ~ 1) → (N, 5) [cls, x1, y1, x2, y2] 픽셀"""
    a = np.loadtxt(txt, ndmin=2) if Path(txt).exists() and Path(txt).stat().st_size else np.zeros((0, 5))
    cx, cy, bw, bh = a[:, 1] * w, a[:, 2] * h, a[:, 3] * w, a[:, 4] * h
    return np.c_[a[:, 0], cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2]


def box_iou(a, b):
    """(N, 4) × (M, 4) → (N, M) IoU"""
    lt = np.maximum(a[:, None, :2], b[None, :, :2])
    rb = np.minimum(a[:, None, 2:], b[None, :, 2:])
    inter = np.clip(rb - lt, 0, None).prod(2)
    area = lambda x: (x[:, 2] - x[:, 0]) * (x[:, 3] - x[:, 1])
    return inter / (area(a)[:, None] + area(b)[None, :] - inter + 1e-9)


def match(pred_boxes, pred_cls, gt):
    """예측마다 IoU 단계별로 '맞힘' 인가 → (N, 10) bool. 같은 클래스 · IoU 높은 짝부터 하나씩 (정답 하나에 예측 하나)"""
    correct = np.zeros((len(pred_boxes), len(IOUV)), bool)
    if not len(pred_boxes) or not len(gt):
        return correct
    iou = box_iou(gt[:, 1:], pred_boxes) * (gt[:, :1] == pred_cls[None, :])   # (정답, 예측) — 다른 클래스는 0
    for i, t in enumerate(IOUV):
        g, p = np.nonzero(iou >= t)
        if len(g):
            m = np.c_[g, p, iou[g, p]]
            m = m[m[:, 2].argsort()[::-1]]
            m = m[np.unique(m[:, 1], return_index=True)[1]]                   # 예측 하나에 정답 하나
            m = m[np.unique(m[:, 0], return_index=True)[1]]                   # 정답 하나에 예측 하나
            correct[m[:, 1].astype(int), i] = True
    return correct


def compute_ap(recall, precision):
    """재현율 · 정밀도 곡선 → AP (101점 보간 — COCO · Ultralytics 와 같음)"""
    mrec = np.concatenate(([0.0], recall, [1.0]))
    mpre = np.concatenate(([1.0], precision, [0.0]))
    mpre = np.flip(np.maximum.accumulate(np.flip(mpre)))                    # 오른쪽에서 본 최댓값 (봉우리 펴기)
    x = np.linspace(0, 1, 101)
    y = np.interp(x, mrec, mpre)
    return float(np.sum((x[1:] - x[:-1]) * (y[1:] + y[:-1]) / 2))           # 사다리꼴 넓이


def ap_per_class(tp, conf, pred_cls, gt_cls, nc):
    """→ 클래스별 (P, R, AP50, AP50-95, 정답 수). P · R 은 F1 (평균) 이 가장 큰 점수 기준에서"""
    order = np.argsort(-conf)
    tp, conf, pred_cls = tp[order], conf[order], pred_cls[order]
    xs = np.linspace(0, 1, 1000)
    P, R, AP, N = np.zeros((nc, 1000)), np.zeros((nc, 1000)), np.zeros((nc, len(IOUV))), np.zeros(nc, int)
    for c in range(nc):
        k = pred_cls == c
        N[c] = n_gt = int((gt_cls == c).sum())
        if not k.any() or not n_gt:
            continue
        fpc, tpc = (1 - tp[k]).cumsum(0), tp[k].cumsum(0)
        rec, pre = tpc / (n_gt + 1e-16), tpc / (tpc + fpc)
        R[c] = np.interp(-xs, -conf[k], rec[:, 0], left=0)
        P[c] = np.interp(-xs, -conf[k], pre[:, 0], left=1)
        AP[c] = [compute_ap(rec[:, j], pre[:, j]) for j in range(len(IOUV))]
    f1 = 2 * P * R / (P + R + 1e-16)
    have = N > 0
    m = f1[have].mean(0)
    w = round(len(m) * 0.1 * 2) // 2 + 1                                    # 곡선을 살짝 고르게 (Ultralytics smooth)
    m = np.convolve(np.r_[np.full(w // 2, m[0]), m, np.full(w // 2, m[-1])], np.ones(w) / w, mode="valid")
    i = int(m.argmax())
    return P[:, i], R[:, i], AP[:, 0], AP.mean(1), N


def evaluate(det, val_dir, names=("person", "helmet", "head"), limit=None):
    """Detector (conf 0.001 로 만든 것) 로 val 이미지를 모두 탐지 → (클래스별 표, 한 장 평균 ms)
    표: 행 = 클래스 + all, 열 = P · R · AP50 · AP50-95 · n (정답 수)"""
    val_dir = Path(val_dir)
    imgs = sorted((val_dir / "images" / "val").glob("*.jpg"))[:limit]
    stats, ms = [], []
    for k, p in enumerate(imgs):
        img = cv2.imread(str(p))
        h, w = img.shape[:2]
        gt = load_labels(val_dir / "labels" / "val" / (p.stem + ".txt"), w, h)
        t0 = time.perf_counter()
        dets = det.detect(img)
        if k:                                                                # 첫 장은 warm-up — 시간에서 뺀다
            ms.append((time.perf_counter() - t0) * 1000)
        pb = np.array([d.xyxy for d in dets], np.float32).reshape(-1, 4)
        pc = np.array([d.cls for d in dets], int)
        stats.append((match(pb, pc, gt), np.array([d.conf for d in dets]), pc, gt[:, 0].astype(int)))
    tp, conf, pc, gc = (np.concatenate(s, 0) for s in zip(*stats))
    P, R, AP50, AP, N = ap_per_class(tp.astype(float), conf, pc, gc, len(names))
    tab = pd.DataFrame({"P": P, "R": R, "AP50": AP50, "AP50-95": AP, "n": N}, index=list(names))
    have = tab["n"] > 0
    tab.loc["all"] = [P[have].mean(), R[have].mean(), AP50[have].mean(), AP[have].mean(), int(N.sum())]
    tab["n"] = tab["n"].astype(int)
    return tab.round(4), round(float(np.mean(ms)), 2) if ms else 0.0
