# SafetyCam Edge — 데이터 분포 리포트
from pathlib import Path


def data_report(label_dir, names, small=0.025):
    images = empty = bad = 0
    boxes = {n: 0 for n in names.values()}
    small_cnt = {n: 0 for n in names.values()}
    # ② 파일마다: images += 1, 빈 줄 뺀 줄 목록, 비었으면 empty += 1
    for f in sorted(Path(label_dir).glob("*.txt")):
        images += 1
        lines = [l for l in f.read_text().splitlines() if l.strip()]
        if not lines:
            empty += 1
        # ③ 줄마다 값 나누기 · 형 바꾸기
        for line in lines:
            c, cx, cy, w, h = line.split()
            c = int(c); cx, cy, w, h = float(cx), float(cy), float(w), float(h)
            # ④ 오류 (없는 번호 · 0~1 밖 · 크기 0) 면 bad += 1, continue
            if c not in names or not all(0 <= v <= 1 for v in (cx, cy, w, h)) or w == 0 or h == 0:
                bad += 1
                continue
            # ⑤ 클래스별 상자 수, 작은 상자 수
            boxes[names[c]] += 1
            if w < small or h < small:
                small_cnt[names[c]] += 1
    # ⑥ 딕셔너리로 돌려주기
    return {"images": images, "empty": empty, "boxes": boxes, "small": small_cnt, "bad": bad}
