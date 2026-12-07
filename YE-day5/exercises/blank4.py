# ✏️ 빈칸 채우기 4 — trtexec 측정 명령 조립
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank4.py
from yecommon import *
check_blanks(__file__)
TRTEXEC = "/usr/src/tensorrt/bin/trtexec"
ENGINE = PROJ / "models" / "helmet_v0.3_640_fp16.engine"
PROF = PROJ / "outputs" / "trtexec_fp16_profile.json"
cmd4 = [TRTEXEC, f"--loadEngine={____}",                     # ① 1교시의 FP16 엔진
        "--warmUp=500", "--duration=10",
        "--____", "--separateProfileRun",                    # ② 층별 시간을 화면에
        f"--exportProfile={____}"]                           # ③ 층별 시간 JSON 경로
print(shlex.join(map(str, cmd4)))

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert cmd4[1] == f"--loadEngine={ENGINE}" and "--dumpProfile" in cmd4 and cmd4[-1] == f"--exportProfile={PROF}"
assert not any(c.startswith("--onnx") for c in map(str, cmd4)), "이미 만든 엔진을 재므로 --onnx 는 없습니다"
print("✅ 통과 — 이 목록을 subprocess.run(cmd4, capture_output=True, text=True) 로 실행하면 됩니다 (예제 4-A)")
print('💡 정리: trtexec = --loadEngine (만든 엔진) + --warmUp · --duration (측정) + --dumpProfile · --exportProfile (층별 시간).')
