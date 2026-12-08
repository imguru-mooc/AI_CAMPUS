# SafetyCam Edge — 평가 결과 표
import pandas as pd


def val_table(metrics):
    rows = {}
    # ② 클래스마다 P · R · AP50 · AP50-95
    for i, c in enumerate(metrics.box.ap_class_index):
        rows[metrics.names[int(c)]] = {"P": float(metrics.box.p[i]), "R": float(metrics.box.r[i]),
                                       "AP50": float(metrics.box.ap50[i]), "AP50-95": float(metrics.box.ap[i])}
    # ③ 전체 (all) 행
    rows["all"] = {"P": metrics.box.mp, "R": metrics.box.mr, "AP50": metrics.box.map50, "AP50-95": metrics.box.map}
    # ④ DataFrame 으로 — 행 · 열 바꾸고 소수 셋째 자리
    return pd.DataFrame(rows).T.round(3)
