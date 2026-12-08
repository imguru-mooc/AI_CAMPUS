# SafetyCam Edge — 공개 데이터 클래스 리매핑
from pathlib import Path


def remap_label_file(src, dst, mapping):
    kept, dropped = [], 0
    # ② 줄마다 (빈 줄 건너뛰기)
    for line in Path(src).read_text().splitlines():
        if not line.strip():
            continue
        # ③ 첫 값 · 나머지 나누기
        c, *rest = line.split()
        # ④ 표에 있으면 번호 바꿔 kept 에, 없으면 dropped += 1
        if int(c) in mapping:
            kept.append(" ".join([str(mapping[int(c)])] + rest))
        else:
            dropped += 1
    # ⑤ 새 파일 쓰기 (남은 게 없으면 빈 파일)
    Path(dst).write_text("\n".join(kept) + ("\n" if kept else ""))
    # ⑥ (남긴 줄 수, 버린 줄 수)
    return len(kept), dropped
