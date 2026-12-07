# ▶ 예제 4A — 4교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex4a.py
from yecommon import *
base = yaml.safe_load(open(PROJ / "config.yaml"))
worker = {"detector": dict(base["detector"], conf=0.10),                 # 탐지는 0.10 까지 받고 0.35 기준은 tracker 가 (2교시)
          "profile": base.get("profile"), "profiles": base.get("profiles", {}),
          "source": {"path": str(VIDEOS["worker_cam"]), "realtime": True, "loop": False},
          "output": {"video": "outputs/v06_worker_cam.mp4", "max_frames": None},
          "zones": [{"name": "loading", "points": ZONE_W}]}
(PROJ / "configs" / "worker.yaml").write_text("# SafetyCam Edge v0.6 — worker 카메라 (worker_zone · worker_cam)\n" + yaml.safe_dump(worker, allow_unicode=True, sort_keys=False))
print("📄 configs/worker.yaml — 구역", worker["zones"][0]["name"], worker["zones"][0]["points"])
for v, fi in [("worker_zone", 30), ("worker_cam", 380)]:
    tmp = dict(worker, source={"path": str(VIDEOS[v])})
    (POUT / "tmp_zone.yaml").write_text(yaml.safe_dump(tmp))
    run_repo("tools.zone_preview", "outputs/tmp_zone.yaml", f"docs/zone_{v}.jpg", fi)    # 저장소에서 python3 -m tools.zone_preview …
show([cv2.imread(str(PROJ / "docs" / f"zone_{v}.jpg")) for v in ["worker_zone", "worker_cam"]],
     ["worker_zone (768×432) · 30번", "worker_cam (1280×720) · 380번 — 같은 비율 좌표"], cols=2, size=7)
