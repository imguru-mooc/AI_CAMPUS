# SafetyCam Edge — 두 백엔드 (.pt · ONNX · 엔진) 결과 비교
from tools.error_gallery import iou


def compare_backends(dets_a, dets_b, iou_thr=0.5):
    pairs, used = [], set()
    # ② a 의 상자마다 같은 클래스 · 안 쓴 b 중 IoU 최대
    for da in dets_a:
        best_j, best_v = -1, 0.0
        for j, db in enumerate(dets_b):
            if j in used or db.cls != da.cls:
                continue
            v = iou(da.xyxy, db.xyxy)
            if v > best_v:
                best_j, best_v = j, v
        # ③ 기준 이상이면 짝으로 기록 (IoU, 점수 차)
        if best_v >= iou_thr:
            used.add(best_j)
            pairs.append((best_v, abs(da.conf - dets_b[best_j].conf)))
    # ④ 결과 딕셔너리
    matched = len(pairs)
    return {"matched": matched, "only_a": len(dets_a) - matched, "only_b": len(dets_b) - matched,
            "mean_iou": sum(p[0] for p in pairs) / matched if matched else 0.0,
            "max_conf_diff": max((p[1] for p in pairs), default=0.0)}
