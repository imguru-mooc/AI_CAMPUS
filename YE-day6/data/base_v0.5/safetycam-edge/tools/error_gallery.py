# SafetyCam Edge — 오류 분석: 예측 ↔ 정답 짝짓기


def iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union > 0 else 0.0


def match_errors(preds, gts, iou_thr=0.5):
    # ① 점수순 정렬 · used · tp · fp
    preds = sorted(preds, key=lambda p: -p[4])
    used, tp, fp = set(), [], []
    # ② 예측마다 같은 클래스 · 안 쓴 정답 중 IoU 가 가장 큰 것
    for p in preds:
        best_j, best_v = -1, 0.0
        for j, g in enumerate(gts):
            if j in used or g[4] != p[5]:
                continue
            v = iou(p[:4], g[:4])
            if v > best_v:
                best_j, best_v = j, v
        # ③ 판정: 기준 이상이면 TP (used 에 추가), 아니면 FP
        if best_v >= iou_thr:
            used.add(best_j); tp.append(p)
        else:
            fp.append(p)
    # ④ 짝이 없는 정답 = FN
    fn = [g for j, g in enumerate(gts) if j not in used]
    # ⑤ 돌려주기
    return {"tp": tp, "fp": fp, "fn": fn}
