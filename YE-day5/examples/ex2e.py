# ▶ 예제 2-E — 2교시 · 실행: cd ~/work/YE-day5 && python3 examples/ex2e.py
from yecommon import *
res = pd.read_csv(PROJ / "docs" / "precision_640.csv")
tab = load("tools.precision_table").compare_precisions(res.to_dict("records"))
display(tab[["engine", "map50", "map50_95", "ms", "size_mb", "d_map50_95", "speedup", "fps_model"]])
print()
display(res.set_index("precision")[["ap50_person", "ap50_helmet", "ap50_head"]])
