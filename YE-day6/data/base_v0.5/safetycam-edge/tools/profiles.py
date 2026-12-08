# SafetyCam Edge — 측정표에서 성능 프로파일 3개 고르기 (accurate · balanced · fast)
import pandas as pd


def pick_profiles(table, min_fps=15.0, max_drop_accurate=0.005, max_drop_balanced=0.02):
    """table: 행마다 name · precision · imgsz · map50_95 · pipe_fps (보드 측정). 기준은 fp32 · 640 행의 map50_95.
    accurate = 손실 ≤ 0.005 인 것 중 가장 빠른 것 · balanced = 손실 ≤ 0.02 이고 FPS ≥ min_fps 인 것 중 가장 빠른 것 · fast = 가장 빠른 것"""
    t = table.copy()
    base = t[(t["precision"] == "fp32") & (t["imgsz"] == 640)]["map50_95"].iloc[0]
    t["drop"] = base - t["map50_95"]
    acc = t[t["drop"] <= max_drop_accurate].sort_values("pipe_fps", ascending=False).iloc[0]
    pool = t[(t["drop"] <= max_drop_balanced) & (t["pipe_fps"] >= min_fps)]
    bal = (pool if len(pool) else t).sort_values("pipe_fps", ascending=False).iloc[0]
    fast = t.sort_values("pipe_fps", ascending=False).iloc[0]
    return {"accurate": acc["name"], "balanced": bal["name"], "fast": fast["name"]}
