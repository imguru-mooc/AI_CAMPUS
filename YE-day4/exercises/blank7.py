# ✏️ 빈칸 채우기 7 — 지금 조건과 기록이 같은가 — 캐시 판단 세 줄
# 할 일: ____ 를 채우고 저장 (:wq) → python3 exercises/blank7.py
from yecommon import *
check_blanks(__file__)
T = DAYDIR / "outputs" / "_blank7"; shutil.rmtree(T, ignore_errors=True); T.mkdir(parents=True)
onnx_path, engine_path = T / "helmet_v0.3.onnx", T / "helmet_v0.3_640.engine"
onnx_path.write_bytes(b"graph"); time.sleep(0.05); engine_path.write_bytes(b"engine")   # ONNX 먼저, 엔진이 나중
meta = {"source": "helmet_v0.3.onnx", "imgsz": 640, "tensorrt": "10.3.0", "build_sec": 312.4}  # 엔진 옆 .json 이라고 치자

want = {"source": onnx_path.____, "imgsz": 640, "tensorrt": "10.3.0"}       # ① 폴더를 뺀 파일 이름
same = all(meta.get(k) == v for k, v in want.____())                        # ② (키, 값) 쌍마다 비교
newer = engine_path.stat().st_mtime >= onnx_path.stat().____                # ③ 마지막으로 고친 시각
print("조건 같음:", same, "| 엔진이 더 새것:", newer, "→", "♻️ 캐시 사용" if same and newer else "🔨 다시 빌드")

# ── ✅ 확인 (고치지 마세요) ──────────────────────────────
assert want["source"] == "helmet_v0.3.onnx", "① 파일 이름만 (폴더 빼고)"
assert same is True and newer is True
assert not all({**meta, "imgsz": 480}.get(k) == v for k, v in want.items()), "imgsz 가 다르면 같지 않아야 합니다"
shutil.rmtree(T)
print("✅ 통과")
print('💡 정리: 캐시를 쓰려면 ① 기록의 source · imgsz · tensorrt 가 지금과 모두 같고 ② 엔진이 ONNX 보다 새것이어야 한다 — 하나라도 아니면 다시 빌드.')
