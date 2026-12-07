# ✏️ 빈칸 채우기 5 — NMS-free 출력 해석하기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank5.py
from yecommon import *
check_blanks(__file__)
r5, pad5 = float(RAWOUT["r"]), tuple(int(v) for v in RAWOUT["pad"])     # 이 사진의 letterbox 배율 · 여백
def decode_e2e(out, conf, r, pad):
    p = out[0]                                             # (300, 6)
    p = p[p[:, ____] >= conf]                              # ① 점수 열 번호
    left, top = pad
    boxes = (p[:, :4] - np.array([left, top, left, top])) / ____   # ② 배율로 나누기
    return boxes, p[:, 4], p[:, ____].astype(int)          # ③ 클래스 열 번호

b5, s5, c5 = decode_e2e(RAWOUT["e2e"], 0.35, r5, pad5)
print(np.round(np.c_[b5, s5, c5], 1))

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# Ultralytics (.pt, nms=False) 결과와 짝 맞추기 (Ultralytics 는 640×480 직사각형 letterbox 라 점수가 조금 다름)
ref = RAWOUT["ref_e2e"]
def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1])); i = ix * iy
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)
matched = sum(any(_iou(b, rb) > 0.9 and c == int(rb[5]) for rb in ref) for b, c in zip(b5, c5))
print(f"내 결과 {len(b5)}개 · Ultralytics {len(ref)}개 · 같은 물체 · 같은 클래스 (IoU>0.9) {matched}개")
assert len(b5) >= 3 and matched == len(b5)
print("✅ 통과")
print('💡 정리: NMS-free 출력은 이미 [x1, y1, x2, y2, score, cls] — 점수만 거르고 (pad 빼기 → r 로 나누기) 원본 좌표로 돌리면 끝.')
