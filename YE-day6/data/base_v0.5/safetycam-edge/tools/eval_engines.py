# 엔진들을 같은 조건 (helmet3 val 206장 · conf 0.001 · batch 1) 으로 평가 → 표 · CSV (v0.5)
#   cd ~/work/safetycam-edge && python3 -m tools.eval_engines docs/precision_640.csv models/a.engine models/b.engine …
import json, sys
from pathlib import Path
import pandas as pd
from safetycam.detector import Detector
from tools.evaluate import evaluate

VAL = Path.home() / "safetycam-data" / "helmet3_val"


def eval_engine(path, limit=None):
    """엔진 하나 → 한 줄 dict (정밀도 · 크기 · mAP · 클래스별 AP50 · ms)"""
    path = Path(path)
    meta = json.loads(path.with_suffix(".json").read_text()) if path.with_suffix(".json").exists() else {}
    det = Detector(str(path), conf=0.001, classes=[0, 1, 2])            # 평가는 낮은 conf 로 (Ultralytics val 과 같음)
    det.imgsz = int(det.model.inputs[0]["shape"][-1])                  # 엔진 입력 크기 (640 · 480) 를 엔진에서
    tab, ms = evaluate(det, VAL, limit=limit)
    print(f"\n{path.name}  ({meta.get('precision', 'fp32')} · {det.imgsz})\n{tab.to_string()}")
    return {"engine": path.name, "precision": meta.get("precision", "fp32"), "imgsz": det.imgsz,
            "map50": tab.loc["all", "AP50"], "map50_95": tab.loc["all", "AP50-95"], "ms": ms,
            "size_mb": round(path.stat().st_size / 1e6, 1),
            **{f"ap50_{c}": tab.loc[c, "AP50"] for c in ["person", "helmet", "head"]},
            **{f"r_{c}": tab.loc[c, "R"] for c in ["person", "helmet", "head"]}}


if __name__ == "__main__":
    out, engines = sys.argv[1], sys.argv[2:]
    rows = [eval_engine(e) for e in engines]
    df = pd.DataFrame(rows)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print("\n" + df[["engine", "precision", "imgsz", "map50", "map50_95", "ms", "size_mb"]].to_string(index=False))
    print(f"→ {out}")
