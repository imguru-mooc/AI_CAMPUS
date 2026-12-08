# ✏️ 빈칸 채우기 2 — nvpmodel 출력에서 모드 이름 · 번호 꺼내기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank2.py
from yecommon import *
check_blanks(__file__)
NVP_SAMPLE = "NV Power Mode: MAXN_SUPER\n2"          # nvpmodel -q 출력 모양 (두 줄)

def parse_nvpmodel(text):
    lines = text.strip().____()                      # ① 줄마다 나누기
    name = lines[0].split(":")[____].strip()         # ② ':' 뒤쪽이 이름
    mode_id = ____(lines[1])                         # ③ 글자 → 정수
    return name, mode_id

print(parse_nvpmodel(NVP_SAMPLE))

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert parse_nvpmodel(NVP_SAMPLE) == ("MAXN_SUPER", 2)
assert parse_nvpmodel("NV Power Mode: 15W\n0") == ("15W", 0)
if IS_JETSON:
    print("이 보드:", parse_nvpmodel(subprocess.run(["nvpmodel", "-q"], capture_output=True, text=True).stdout))
print("✅ 통과")
print('💡 정리: nvpmodel -q 의 첫 줄은 모드 이름, 둘째 줄은 번호 — 측정 기록 (bench.csv) 에 전원 모드를 함께 적는 데 쓴다.')
