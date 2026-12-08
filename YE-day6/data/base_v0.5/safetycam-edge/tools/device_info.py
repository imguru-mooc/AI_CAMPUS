# SafetyCam Edge — 보드 버전 정보 → docs/DEVICE.md
import datetime, json, re, subprocess
from pathlib import Path

JETPACK = {"36.4.3": "6.2", "36.4.4": "6.2.1", "36.5.0": "6.2.2", "36.5.2": "6.2.3"}   # L4T → JetPack


def sh(cmd):
    """명령을 실행해 출력 글자를 돌려준다 (실패하면 빈 글자)"""
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""


def parse_l4t(text):
    m = re.search(r"R(\d+) \(release\), REVISION: ([\d.]+)", text)
    return f"{m.group(1)}.{m.group(2)}" if m else "unknown"


def _py_version(mod):
    """시스템 Python 에서 모듈 버전 (없으면 unknown)"""
    try:
        return __import__(mod).__version__
    except Exception:
        return "unknown"


def collect():
    """보드 본체에서 버전 정보를 모은다 (Jetson 이 아니면 대부분 unknown)"""
    rel = Path("/etc/nv_tegra_release")
    l4t = parse_l4t(rel.read_text() if rel.exists() else "")
    if l4t.count(".") == 1:
        l4t += ".0"                                       # 36.5 → 36.5.0
    vj, cuda = Path("/usr/local/cuda/version.json"), "unknown"
    if vj.exists():
        cuda = json.loads(vj.read_text())["cuda"]["version"]
    return {
        "보드": sh("tr -d '\\0' < /proc/device-tree/model") or "unknown",
        "L4T": l4t,
        "JetPack": JETPACK.get(l4t, "unknown"),
        "CUDA": cuda,
        "TensorRT": sh("dpkg-query -W -f='${Version}' tensorrt") or "unknown",
        "cuDNN": sh("dpkg-query -W -f='${Version}' libcudnn9-cuda-12") or "unknown",
        "전원 모드": (sh("nvpmodel -q").splitlines() or ["unknown"])[0].replace("NV Power Mode: ", ""),
        "Python TensorRT": _py_version("tensorrt"),
        "OpenCV": _py_version("cv2"),
    }


def write_device_md(info, path):
    lines = ["# 보드 정보 (DEVICE.md)", "", f"기록 날짜: {datetime.date.today().isoformat()}", ""]
    # ② 표 머리 두 줄
    lines += ["| 항목 | 값 |", "|---|---|"]
    # ③ info 의 항목마다 한 줄
    for k, v in info.items():
        lines.append(f"| {k} | {v} |")
    # ④ 폴더 만들기 → 저장 → Path 돌려주기
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("\n".join(lines) + "\n")
    return Path(path)
