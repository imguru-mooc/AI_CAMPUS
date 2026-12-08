# SafetyCam Edge — imgsz 별 정확도 · 속도 표
import pandas as pd
from ultralytics import YOLO


def size_table(model_path, data, sizes=(320, 480, 640), device="cpu"):
    rows = {}
    # ② imgsz 마다 평가
    for s in sizes:
        m = YOLO(str(model_path)).val(data=str(data), imgsz=s, batch=16, plots=False, verbose=False, device=device)
        # ③ head (2번 클래스) 의 위치
        k = list(m.box.ap_class_index).index(2)
        # ④ 한 줄 기록
        rows[s] = {"mAP50": m.box.map50, "mAP50-95": m.box.map, "head_AP50": float(m.box.ap50[k]),
                   "head_R": float(m.box.r[k]), "ms": m.speed["inference"]}
    # ⑤ DataFrame 으로 돌려주기
    return pd.DataFrame(rows).T.round(3)
