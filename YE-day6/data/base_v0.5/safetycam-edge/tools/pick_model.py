# SafetyCam Edge — 제품 모델 고르기
from pathlib import Path
import shutil
import pandas as pd


def pick_model(run_dir, out_path, fallback, min_map50=0.3):
    # ① results.csv 읽기 + 열 이름 공백 지우기
    df = pd.read_csv(Path(run_dir) / "results.csv")
    df.columns = [c.strip() for c in df.columns]
    # ② best 줄 · epoch · mAP50
    i = df["metrics/mAP50-95(B)"].idxmax()
    epoch = int(df.loc[i, "epoch"])
    map50 = float(df.loc[i, "metrics/mAP50(B)"])
    # ③ best.pt 가 있고 기준 이상이면 best.pt, 아니면 기준 모델
    best = Path(run_dir) / "weights" / "best.pt"
    if best.exists() and map50 >= min_map50:
        src, name = best, "best.pt"
    else:
        src, name = Path(fallback), "기준 모델"
    # ④ 복사 (폴더 먼저 만들기)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out_path)
    # ⑤ 결과 딕셔너리
    return {"source": name, "epoch": epoch, "map50": round(map50, 3)}
