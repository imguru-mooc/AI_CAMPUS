# SafetyCam Edge — 학습 실험 비교
from pathlib import Path
import pandas as pd


def compare_runs(run_dirs):
    rows = {}
    # ② 폴더마다 results.csv 읽기 + 열 이름 공백 지우기
    for d in run_dirs:
        df = pd.read_csv(Path(d) / "results.csv")
        df.columns = [c.strip() for c in df.columns]
        # ③ best 줄 (val mAP50-95 최대)
        i = df["metrics/mAP50-95(B)"].idxmax()
        # ④ 폴더 이름 → best_epoch · mAP50 · mAP50-95 · P · R
        rows[Path(d).name] = {"best_epoch": int(df.loc[i, "epoch"]), "mAP50": df.loc[i, "metrics/mAP50(B)"],
                              "mAP50-95": df.loc[i, "metrics/mAP50-95(B)"], "P": df.loc[i, "metrics/precision(B)"],
                              "R": df.loc[i, "metrics/recall(B)"]}
    # ⑤ mAP50-95 가 높은 순으로 정렬해 돌려주기
    return pd.DataFrame(rows).T.sort_values("mAP50-95", ascending=False).round(3)
