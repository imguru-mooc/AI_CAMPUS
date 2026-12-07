# ✏️ 빈칸 채우기 4 — 비율 좌표 → 픽셀 · 발 위치 판정
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank4.py
from yecommon import *
check_blanks(__file__)
ZONE_W = [[0.55, 0.60], [0.80, 0.55], [0.99, 0.68], [0.99, 0.88], [0.70, 0.82]]       # 적재 구역 (비율)
W, H = DETS["worker_zone"]["wh"]
poly = np.array([[x * ____, y * H] for x, y in ZONE_W], dtype=np.float32)            # ① 비율 → 픽셀
p30 = max([d for d in dets_at("worker_zone", 30, 0.35) if d.cls == 0], key=lambda d: d.conf)
x1, y1, x2, y2 = p30.xyxy
foot = ((x1 + x2) / 2, ____)                                                           # ② 발 = 아래쪽 가운데
inside = cv2.pointPolygonTest(poly, foot, ____) >= 0                                   # ③ 부호만 (안 +1 · 선 0 · 밖 −1)
print("구역 (픽셀):", poly.round().astype(int).tolist())
print(f"발 ({foot[0]:.0f}, {foot[1]:.0f}) → {'구역 안 🚫' if inside else '밖'}")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert poly.shape == (5, 2) and abs(poly[0, 0] - 0.55 * 768) < 1e-3
assert inside, "30번 프레임 사람의 발은 구역 안"
centre = ((x1 + x2) / 2, (y1 + y2) / 2)
print("같은 사람의 상자 중심은:", "안" if cv2.pointPolygonTest(poly, centre, False) >= 0 else "밖 — 중심으로 판정하면 놓친다")
print("✅ 통과")
print('💡 정리: 비율 × (W, H) = 픽셀, 발 = ((x1 + x2) / 2, y2), pointPolygonTest(…, False) ≥ 0 이면 안 (선 위 포함).')
