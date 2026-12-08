# SafetyCam Edge — 정밀도별 결과 표 (FP32 · FP16 · INT8)
import pandas as pd


def compare_precisions(rows, base="fp32"):
    """rows: [{"precision", "map50_95", "ms", "size_mb", …}, …] → base 대비 정확도 차이 · 속도 배수가 붙은 표"""
    # ① 정밀도를 행 이름으로
    df = pd.DataFrame(rows).set_index("precision")
    # ② base 행과의 mAP50-95 차이 (음수 = 떨어짐)
    df["d_map50_95"] = (df["map50_95"] - df.loc[base, "map50_95"]).round(4)
    # ③ 속도 배수 = base ms ÷ 이 행 ms
    df["speedup"] = (df.loc[base, "ms"] / df["ms"]).round(2)
    # ④ FPS (모델만) = 1000 ÷ ms
    df["fps_model"] = (1000 / df["ms"]).round(1)
    return df


# ── ap_drop (v0.5 · 5교시) — 클래스별 AP 손실표 ──
def ap_drop(ap_ref, ap_new, limit=0.02):
    """클래스별 AP 두 dict → 떨어진 양 · 기준 넘었나 표 (INT8 확인용)"""
    rows = []
    for name in ap_ref:
        drop = round(ap_ref[name] - ap_new[name], 4)                        # 양수 = 떨어짐
        rows.append({"class": name, "ref": ap_ref[name], "new": ap_new[name], "drop": drop, "over": drop > limit})
    return pd.DataFrame(rows).set_index("class")
# ── end ap_drop ──
