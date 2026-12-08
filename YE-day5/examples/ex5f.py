# ▶ 예제 5F — 5교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex5f.py
from yecommon import *
pt_ = load("tools.precision_table")
r5 = pd.read_csv(PROJ / "docs" / "precision_640_int8.csv").set_index("engine")
display(r5[["precision", "map50", "map50_95", "ms", "size_mb"]])
cls = ["person", "helmet", "head"]
ap = lambda eng: {c: r5.loc[eng, f"ap50_{c}"] for c in cls}
print("\n① 출력 방식 — FP16 NMS-free → FP16 one-to-many (drop 이 음수면 one-to-many 가 높음)")
display(pt_.ap_drop(ap("helmet_v0.3_640_fp16.engine"), ap("helmet_v0.3_640_fp16_o2m.engine")))
print("\n② INT8 양자화 — FP16 one-to-many → INT8 (기준 0.02)")
d2 = pt_.ap_drop(ap("helmet_v0.3_640_fp16_o2m.engine"), ap("helmet_v0.3_640_int8.engine"))
display(d2)
print("기준 (0.02) 을 넘게 떨어진 클래스:", list(d2.index[d2["over"]]) or "없음")
