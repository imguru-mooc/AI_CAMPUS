# ✏️ 빈칸 채우기 1 — L4T 버전 글자에서 숫자 꺼내기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank1.py
from yecommon import *
check_blanks(__file__)
JETPACK = {"36.4.3": "6.2", "36.4.4": "6.2.1", "36.5.0": "6.2.2", "36.5.2": "6.2.3"}   # L4T → JetPack

def parse_l4t(text):
    m = re.____(r"R(\d+) \(release\), REVISION: ([\d.]+)", text)      # ① 글 안에서 패턴 찾기
    if m is None:
        return "unknown"
    return f"{m.group(____)}.{m.group(2)}"                               # ② 첫 번째 ( ) = 36

SAMPLE = "# R36 (release), REVISION: 4.4, GCID: ..., BOARD: generic, EABI: aarch64"   # 첫 줄 모양
l4t = parse_l4t(SAMPLE)
jetpack = JETPACK[____]                                                  # ③ 표에서 찾을 열쇠
print("L4T", l4t, "→ JetPack", jetpack)

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
# ✅ 확인
assert parse_l4t(SAMPLE) == "36.4.4", parse_l4t(SAMPLE)
assert parse_l4t("아무 글자") == "unknown"
assert jetpack == "6.2.1"
if IS_JETSON:
    print("이 보드:", parse_l4t(Path("/etc/nv_tegra_release").read_text()))
print("✅ 통과")
print('💡 정리: L4T 번호는 /etc/nv_tegra_release 첫 줄에 있다 — R36 · REVISION 4.4 = L4T 36.4.4 = JetPack 6.2.1. 직접 구현 1-1 에서 이 함수로 DEVICE.md 를 쓴다.')
