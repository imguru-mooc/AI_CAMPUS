# ✏️ 빈칸 채우기 7 — 사건 기록을 표로 요약하기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank7.py
from yecommon import *
check_blanks(__file__)
ev7 = pd.read_csv(POUT / "events_worker_cam.csv")
starts = ev7[ev7["kind"] == "____"]                                   # ① 시작 줄만
per_rule = starts.groupby("____").size()                              # ② 규칙마다 몇 번
mean_len = ev7[ev7["kind"] == "end"]["duration_s"].____()             # ③ 평균 길이 (초)
print(per_rule.to_string()); print(f"평균 길이 {mean_len:.2f}초 · 스냅샷 {starts['snapshot'].notna().sum()}장")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert dict(per_rule) == {"zone:loading": 2} and abs(mean_len - 2.58) < 1e-9, (dict(per_rule), mean_len)
print("✅ 통과 — 적재 구역 침입 2번 · 평균 2.58초")
print('💡 정리: start 줄만 골라 rule 로 groupby().size(), 길이는 end 줄의 duration_s 평균 — (2.23 + 2.93) ÷ 2 = 2.58초.')
