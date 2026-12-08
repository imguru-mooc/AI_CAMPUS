# SafetyCam Edge — 모델 카드 쓰기
from pathlib import Path


def write_model_card(path, info):
    lines = [f"# 모델 카드 — {info['name']}", ""]
    # ② 모델 · 데이터 절
    lines += ["## 모델"] + [f"- {k}: {v}" for k, v in info["model"].items()] + [""]
    lines += ["## 데이터"] + [f"- {k}: {v}" for k, v in info["data"].items()] + [""]
    # ③ 지표 표
    lines += ["## 지표", "| 클래스 | P | R | AP50 | AP50-95 |", "|---|---|---|---|---|"]
    for name, r in info["metrics"].iterrows():
        lines.append(f"| {name} | {r['P']:.3f} | {r['R']:.3f} | {r['AP50']:.3f} | {r['AP50-95']:.3f} |")
    lines.append("")
    # ④ 알려진 한계 · 권장 설정
    lines += ["## 알려진 한계"] + [f"- {x}" for x in info["limits"]] + [""]
    lines += ["## 권장 설정"] + [f"- {k}: {v}" for k, v in info["recommend"].items()]
    # ⑤ 저장하고 경로 돌려주기
    Path(path).write_text("\n".join(lines) + "\n")
    return Path(path)
