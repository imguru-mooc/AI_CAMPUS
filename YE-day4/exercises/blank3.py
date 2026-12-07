# ✏️ 빈칸 채우기 3 — trtexec 명령을 목록으로 조립하기
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank3.py
from yecommon import *
check_blanks(__file__)
TRTEXEC = "/usr/src/tensorrt/bin/trtexec"

def trtexec_cmd(onnx, engine, fp16=False):
    cmd = [TRTEXEC, f"--onnx={onnx}", f"--____={engine}"]     # ① 엔진을 저장하는 옵션 이름
    if ____:                                                 # ② FP16 을 원할 때만 (Day 5)
        cmd.append("--fp16")
    return cmd

cmd = trtexec_cmd("deploy/helmet_v0.3.onnx", "models/helmet_v0.3.engine")
print(" ".____(cmd))                                         # ③ 목록 → 한 줄 명령

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert cmd == [TRTEXEC, "--onnx=deploy/helmet_v0.3.onnx", "--saveEngine=models/helmet_v0.3.engine"], cmd
assert trtexec_cmd("a.onnx", "b.engine", fp16=True)[-1] == "--fp16"
assert len(trtexec_cmd("a.onnx", "b.engine")) == 3, "fp16=False 면 --fp16 이 없어야 합니다"
print("✅ 통과")
print('💡 정리: trtexec = --onnx (출발점) + --saveEngine (저장할 엔진) [+ --fp16]. 7교시 ensure_engine 이 이 목록으로 엔진을 만든다.')
