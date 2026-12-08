# ▶ 예제 1A — 1교시 · 실행: cd ~/work/YE-day4 && python3 examples/ex1a.py
from yecommon import *
rows = []
for n in ["classroom_1080p", "worker_cam", "hallway_walk"]:
    cap = cv2.VideoCapture(str(VIDEOS[n]))
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))   # 가로 · 세로
    fps = cap.get(cv2.CAP_PROP_FPS)                                                          # 1초에 몇 장
    cap.release()
    rows.append({"영상": n, "크기": f"{w}×{h}", "FPS": fps, "1초 픽셀 (백만)": round(w * h * fps / 1e6, 1)})
spec = pd.DataFrame(rows).set_index("영상")
display(spec)
r = spec.loc["classroom_1080p", "1초 픽셀 (백만)"] / spec.loc["hallway_walk", "1초 픽셀 (백만)"]
print(f"1080p 30 FPS 는 768×432 10 FPS 보다 1초에 약 {r:.0f}배 많은 픽셀을 풀어야 합니다")
show([get_frame(VIDEOS["classroom_1080p"], 90), get_frame(VIDEOS["hallway_walk"], 90)], ["classroom_1080p — 1920×1080 · 30 FPS", "hallway_walk — 768×432 · 10 FPS"])
