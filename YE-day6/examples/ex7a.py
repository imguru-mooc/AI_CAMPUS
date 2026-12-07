# ▶ 예제 7A — 7교시 · 실행: cd ~/work/YE-day6 && python3 examples/ex7a.py
from yecommon import *
# config.yaml (store_cam · 구역 display) 과 configs/worker.yaml 에 v0.6 칸 넣기
V06 = {"tracker": CFG6["tracker"], "ppe": CFG6["ppe"], "rules": CFG6["rules"], "alarm": {"cooldown_sec": 10.0, "gpio": {"line": "PQ.06", "on_sec": 1, "enabled": True}}}
for path, zones, tag in [(PROJ / "config.yaml", [{"name": "display", "points": ZONE_S}], "store"),
                         (PROJ / "configs" / "worker.yaml", [{"name": "loading", "points": ZONE_W}], "worker")]:
    c = yaml.safe_load(open(path))
    c["detector"]["conf"] = 0.10                                        # 낮은 점수 상자까지 받는다 (2단계 매칭)
    c.update(V06, zones=zones, events={"csv": f"outputs/events_{tag}.csv", "snapshots": f"outputs/events_{tag}"})
    c["output"] = {"video": f"outputs/v06_{tag}.mp4", "max_frames": None}
    path.write_text(f"# SafetyCam Edge v0.6 설정 ({tag}) — 추적 · 짝짓기 · 구역 · 규칙 · 경보 · 기록\n" + yaml.safe_dump(c, allow_unicode=True, sort_keys=False, default_flow_style=None))
print((PROJ / "config.yaml").read_text())
