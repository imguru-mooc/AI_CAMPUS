# SafetyCam Edge — trtexec 출력 읽기
import json, re


def parse_summary(text):
    """trtexec 출력 글자 → {"throughput_qps", "latency_mean_ms", "gpu_mean_ms", "gpu_median_ms", "gpu_p99_ms"}"""
    out = {}
    # ① Throughput: 507.399 qps
    m = re.search(r"Throughput: ([\d.]+) qps", text)
    if m:
        out["throughput_qps"] = float(m.group(1))
    # ② Latency 줄의 mean
    m = re.search(r"Latency: .*?mean = ([\d.]+) ms", text)
    if m:
        out["latency_mean_ms"] = float(m.group(1))
    # ③ GPU Compute Time 줄의 mean · median · percentile(99%)
    m = re.search(r"GPU Compute Time: .*?mean = ([\d.]+) ms, median = ([\d.]+) ms.*?percentile\(99%\) = ([\d.]+) ms", text)
    if m:
        out["gpu_mean_ms"], out["gpu_median_ms"], out["gpu_p99_ms"] = map(float, m.groups())
    return out


def top_layers(profile_json, n=10):
    """--exportProfile 로 저장한 JSON → 평균 시간이 긴 층 n 개 [(이름, ms, %)]"""
    rows = [r for r in json.load(open(profile_json)) if "name" in r]
    total = sum(r.get("averageMs", 0) for r in rows) or 1
    rows = sorted(rows, key=lambda r: -r.get("averageMs", 0))[:n]
    return [(r["name"], round(r["averageMs"], 3), round(100 * r["averageMs"] / total, 1)) for r in rows]
