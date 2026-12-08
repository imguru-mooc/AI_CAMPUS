# ✅ 직접 구현 5-1 확인 — python3 ye.py check 5
from yecommon import *
# 개발 PC 의 실제 one-to-many 출력 → Ultralytics (ONNX Runtime · NMS) 결과와 비교
pp = load("safetycam.postprocess")
r5, pad5 = float(RAWOUT["r"]), tuple(int(v) for v in RAWOUT["pad"])
lb5, r_, pad_ = pp.letterbox(RAWOUT["frame"])
assert lb5.shape == (640, 640, 3) and abs(r_ - r5) < 1e-9 and pad_ == pad5 and pp.to_blob(lb5).shape == (1, 3, 640, 640)
b, s, c = pp.decode_raw(RAWOUT["o2m"], 0.35, r5, pad5, iou=0.7)
ref = RAWOUT["ref_o2m"]
mine = np.c_[b, s, c][np.argsort(-s)] if len(s) else np.zeros((0, 6))
print("내 decode_raw:\n", np.round(mine, 1)); print("Ultralytics:\n", np.round(ref, 1))
assert len(mine), "결과가 비었습니다 — ① ~ ④ 를 채웠나요? (뼈대의 return 을 바꿔야 합니다)"
assert len(mine) == len(ref), f"상자 수가 다릅니다 ({len(mine)} vs {len(ref)}) — 많으면 ④ NMS, 적으면 ② 거르기 · ④ 클래스별 (4096) 확인"
assert np.abs(mine[:, :4] - ref[:, :4]).max() < 0.5, "상자 좌표가 다릅니다 — ③ cx, cy, w, h → x1, y1, x2, y2 와 unletterbox 확인"
assert np.abs(mine[:, 4] - ref[:, 4]).max() < 1e-3 and (mine[:, 5] == ref[:, 5]).all()
helmet_head = int(((c == 1) | (c == 2)).sum())
print(f"✅ safetycam/postprocess.py (decode_raw) 완성 — Ultralytics 와 {len(ref)}개 모두 같음 (같은 자리의 helmet · head {helmet_head}개도 클래스별로 남음)")
