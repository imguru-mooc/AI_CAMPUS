# ✏️ 빈칸 채우기 6 — CSV 한 줄 덧붙이기 · 사진 저장
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank6.py
from yecommon import *
check_blanks(__file__)
import csv
demo_csv, demo_jpg = POUT / "demo_events.csv", POUT / "demo_evt.jpg"
with open(demo_csv, "w", newline="") as f:
    csv.writer(f).writerow(["time_s", "kind", "rule", "track_id", "duration_s", "snapshot"])      # 머리줄 (처음 한 번)
frame6 = get_frame(VIDEOS["worker_cam"], 304)
cv2.____(str(demo_jpg), frame6)                                                  # ① 그림 → jpg 파일
with open(demo_csv, "____", newline="") as f:                                    # ② 덧붙이기 모드
    csv.____(f).writerow([10.13, "start", "zone:loading", 3, 0.0, str(demo_jpg)])  # ③ 쓰는 도구
print(open(demo_csv).read())

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
lines = open(demo_csv).read().strip().splitlines()
assert len(lines) == 2 and lines[0].startswith("time_s") and lines[1].startswith("10.13,start,zone:loading,3"), lines
assert demo_jpg.exists() and cv2.imread(str(demo_jpg)).shape == (720, 1280, 3)
print("✅ 통과 — 머리줄 + 사건 한 줄 · 사진 1280×720")
print("💡 정리: 기록은 'a' (덧붙이기) 로 열어 csv.writer(f).writerow(목록), 사진은 cv2.imwrite(경로, 그림). 'w' 는 머리줄을 쓸 때 한 번만.")
