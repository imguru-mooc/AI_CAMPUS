# SafetyCam Edge — 단계별 시간 측정
import contextlib, time
from collections import defaultdict
import numpy as np
import pandas as pd


class StageTimer:
    def __init__(self):
        self.records = defaultdict(list)          # 단계 이름 → ms 목록

    @contextlib.contextmanager
    def __call__(self, name):                     # with timer("detect"): ... 블록의 시간을 잰다
        t0 = time.perf_counter()                  # 들어갈 때 시계
        try:
            yield                                 # ← 여기서 with 블록 안의 코드가 실행된다
        finally:
            self.records[name].append((time.perf_counter() - t0) * 1000)   # 나올 때 ms 기록

    def summary(self):
        rows = {}
        # ② ③ 단계마다 {"mean_ms": 평균, "p95_ms": 95 백분위} → rows[단계]
        for name, ms in self.records.items():
            rows[name] = {"mean_ms": float(np.mean(ms)), "p95_ms": float(np.percentile(ms, 95))}
        return pd.DataFrame.from_dict(rows, orient="index")

    def fps(self):
        # ① 단계별 평균의 합 (= 한 프레임 ms)
        total = sum(float(np.mean(ms)) for ms in self.records.values())
        # ② 1000 ÷ 합
        return 1000.0 / total
