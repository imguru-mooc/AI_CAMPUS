# ▶ 예제 4A — 4교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex4a.py
from yecommon import *
TRTEXEC = "/usr/src/tensorrt/bin/trtexec"
tl = load("tools.trtexec_log")
rows = {}
for prec in ["fp32", "fp16", "int8"]:
    eng = E / f"helmet_v0.3_640_{prec}.engine"
    cmd = [TRTEXEC, f"--loadEngine={eng}", "--warmUp=500", "--duration=10",
           "--dumpProfile", "--separateProfileRun", f"--exportProfile={PROJ / 'outputs' / f'trtexec_{prec}_profile.json'}"]
    print("⏱", prec, "…")
    log = subprocess.run(cmd, capture_output=True, text=True).stdout
    (PROJ / "outputs" / f"trtexec_{prec}.log").write_text(log)
    rows[prec] = tl.parse_summary(log)
display(pd.DataFrame(rows).T)
print("\nFP16 층별 상위 8개:")
for name, ms, pct in tl.top_layers(PROJ / "outputs" / "trtexec_fp16_profile.json", 8):
    print(f"{pct:5.1f}%  {ms:7.3f} ms  {name[:80]}")
