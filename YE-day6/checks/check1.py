# ✅ 직접 구현 1-1 확인 — python3 ye.py check 1
from yecommon import *
# ✅ 확인 — 정해진 예 + 실제 상자
tk = load("safetycam.tracker")
M = tk.iou_matrix([[0, 0, 10, 10], [20, 20, 30, 30]], [[0, 0, 10, 10], [5, 0, 15, 10], [100, 100, 110, 110]])
print(np.round(M, 3))
assert M.shape == (2, 3) and abs(M[0, 0] - 1) < 1e-9 and abs(M[0, 1] - 1 / 3) < 1e-9 and M[1].max() == 0
assert tk.iou_matrix([], [[0, 0, 1, 1]]).shape == (0, 1)
a = [d for d in dets_at("one_by_one", 100, 0.35) if d.cls == 0][0].xyxy        # 빈칸 1 의 두 상자
b = [d for d in dets_at("one_by_one", 101, 0.35) if d.cls == 0][0].xyxy
assert abs(tk.iou_matrix([a], [b])[0, 0] - 0.99545) < 1e-4, "빈칸 1 의 값 (0.995) 과 같아야 합니다"
m1 = tk.greedy_match(np.array([[0.9, 0.1], [0.3, 0.6]]), 0.2); m2 = tk.greedy_match(np.array([[0.9, 0.1], [0.3, 0.6]]), 0.7)
print(m1, m2)
assert m1 == ([(0, 0), (1, 1)], [], []) and m2 == ([(0, 0)], [1], [1])
assert tk.greedy_match(np.array([[0.5, 0.8], [0.7, 0.1]]), 0.2)[0] == [(0, 1), (1, 0)], "큰 칸부터 — 0.8 을 먼저"
assert tk.greedy_match(np.zeros((0, 3)), 0.2) == ([], [], [0, 1, 2])
print("✅ safetycam/tracker.py (iou_matrix · greedy_match) 완성")
