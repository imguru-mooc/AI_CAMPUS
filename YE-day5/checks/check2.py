# ✅ 직접 구현 2-1 확인 — python3 ye.py check 2
from yecommon import *
# Ultralytics 공개 벤치마크 (Orin Nano Super · YOLO26n · COCO) 숫자로 시험
pt_ = load("tools.precision_table")
PUBLIC = [{"precision": "fp32", "map50_95": 0.4770, "ms": 7.53, "size_mb": 11.3},
          {"precision": "fp16", "map50_95": 0.4800, "ms": 4.57, "size_mb": 8.1},
          {"precision": "int8", "map50_95": 0.4490, "ms": 3.80, "size_mb": 5.3}]
tab = pt_.compare_precisions(PUBLIC)
assert tab is not None, "④ df 를 돌려줘야 합니다 (뼈대의 pass 를 지우고 return df)"
display(tab)
assert list(tab.index) == ["fp32", "fp16", "int8"], "① precision 을 행 이름으로 (set_index)"
assert tab.loc["fp32", "d_map50_95"] == 0 and tab.loc["fp32", "speedup"] == 1
assert tab.loc["fp16", "speedup"] == 1.65 and tab.loc["int8", "speedup"] == 1.98
assert tab.loc["int8", "d_map50_95"] == -0.028 and tab.loc["fp16", "fps_model"] == 218.8
print("✅ tools/precision_table.py (compare_precisions) 완성")
