# ✅ 직접 구현 4-1 확인 — python3 ye.py check 4
from yecommon import *
# NVIDIA TensorRT 문서 (Best Practices) 의 예시 줄로 시험
TRTEXEC_DOC = """[04/25/2024-23:57:45] [I] Throughput: 507.399 qps
[04/25/2024-23:57:45] [I] Latency: min = 1.96301 ms, max = 1.97534 ms, mean = 1.96921 ms, median = 1.96917 ms, percentile(90%) = 1.97122 ms, percentile(95%) = 1.97229 ms, percentile(99%) = 1.97424 ms
[04/26/2024-00:31:43] [I] GPU Compute Time: min = 1.22559 ms, max = 1.23608 ms, mean = 1.2303 ms, median = 1.22998 ms, percentile(90%) = 1.23193 ms, percentile(95%) = 1.23291 ms, percentile(99%) = 1.23395 ms"""
tl = load("tools.trtexec_log")
s4 = tl.parse_summary(TRTEXEC_DOC)
print(s4)
assert "throughput_qps" in s4, "① Throughput 을 찾지 못했습니다"
assert "latency_mean_ms" in s4, "② Latency 의 mean 을 찾지 못했습니다"
assert "gpu_p99_ms" in s4, "③ GPU Compute Time 의 세 값을 찾지 못했습니다"
assert s4 == {"throughput_qps": 507.399, "latency_mean_ms": 1.96921, "gpu_mean_ms": 1.2303, "gpu_median_ms": 1.22998, "gpu_p99_ms": 1.23395}, "숫자가 예시와 다릅니다 — .*? (가장 짧게) 를 확인"
assert tl.parse_summary("아무것도 없음") == {}
print("✅ tools/trtexec_log.py (parse_summary) 완성")
