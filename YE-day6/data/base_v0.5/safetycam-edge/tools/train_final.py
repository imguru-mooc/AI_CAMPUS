# SafetyCam Edge — 기록을 남기는 최종 학습
import datetime
from pathlib import Path
import torch, ultralytics, yaml
from ultralytics import YOLO


def train_final(start, args, project, name="helmet_v03", device="cpu"):
    # ① 학습 (출발점에서)
    model = YOLO(str(start))
    model.train(**args, project=str(Path(project).resolve()), name=name, exist_ok=True, device=device)
    # ② 결과 폴더
    run_dir = Path(model.trainer.save_dir)
    # ③ 기록 딕셔너리 (start · args · ultralytics · torch · date)
    record = {"start": str(start), "args": args, "ultralytics": ultralytics.__version__,
              "torch": str(torch.__version__), "date": datetime.date.today().isoformat()}
    # ④ train_record.yaml 저장
    (run_dir / "train_record.yaml").write_text(yaml.safe_dump(record, allow_unicode=True, sort_keys=False))
    # ⑤ 돌려주기
    return run_dir
