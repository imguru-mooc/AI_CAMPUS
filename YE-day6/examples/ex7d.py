# ▶ 예제 7D — 7교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex7d.py
from yecommon import *
# MODEL_CARD.md 에 v0.6 절 (두 번 실행해도 한 번만)
ev_s = pd.read_csv(POUT / "events_store.csv")
card = PROJ / "deploy" / "MODEL_CARD.md"
st_s = ev_s[ev_s["kind"] == "start"]
lines = ["", "## 규칙 · 경보 (v0.6)",
         "| 항목 | 값 |", "|---|---|",
         f"| 추적 | ByteTrack 방식 (numpy) — high {CFG6['tracker']['high']} · low {CFG6['tracker']['low']} · buffer {CFG6['tracker']['buffer']} 프레임 · min_hits {CFG6['tracker']['min_hits']} |",
         "| 착용 판단 | 머리 자리 (y1 − 0.1h ~ y1 + 0.35h) 안 부품 — head 일 때만 미착용 의심 |",
         f"| 규칙 | no_helmet on {CFG6['rules']['no_helmet']['on_sec']}s · off {CFG6['rules']['no_helmet']['off_sec']}s / 구역 on {CFG6['rules']['zone']['on_sec']}s · off {CFG6['rules']['zone']['off_sec']}s |",
         "| 경보 | 같은 규칙 쿨다운 10초 · 화면 띠 · 콘솔 · events.csv · 스냅샷 · 40핀 7번 (PQ.06) LED · 부저 1초 |",
         f"| store_cam replay (20초) | 시작 사건 {len(st_s)} ({', '.join(f'{r} {n}' for r, n in st_s.groupby('rule').size().items())}) |",
         "", "- 한계: 모델이 모자를 helmet 으로 보면 미착용을 놓친다 (store_aisle · store_cam ID 1). 사람이 화면 아래 끝에 잘리면 발 위치가 위로 찍힌다."]
card.write_text(card.read_text().split("\n## 규칙 · 경보 (v0.6)")[0].rstrip() + "\n" + "\n".join(lines) + "\n")
print("\n".join(lines))
