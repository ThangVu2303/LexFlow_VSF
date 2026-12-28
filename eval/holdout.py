"""One final score on held-out cases, separate from numbered development runs."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import build_benchmark
import grade
import run_eval

HERE = Path(__file__).resolve().parent
RESULT = HERE / "holdout-result.json"


def select(cases, dev_ids):
    items = [c for c in cases if c["nhan"]["split"] == "holdout"]
    ids = {c["id"] for c in items}
    if len(items) != 10 or len(ids) != 10 or ids.intersection(dev_ids):
        raise ValueError("Cần đúng 10 ca holdout độc lập với benchmark.")
    return items


def score(items, answer, tracing):
    citations = grade.load_citations()
    counts = dict(passed=0, C1=0, C2=0, C3=0, calls=0, tokens_in=0, tokens_out=0)
    for index, case in enumerate(items, 1):
        # The agent sees only the input. Keep labels and per-case failures out of the report.
        payload = {k: v for k, v in case.items() if k not in ("id", "nhan")}
        run, _ = run_eval.call_case(answer, tracing, f"holdout-{index}", json.dumps(payload, ensure_ascii=False))
        if run["error"]:
            raise RuntimeError(f"Lỗi thực thi ở ca số {index}. Chưa có điểm holdout hợp lệ.")
        output = run["output"]
        expected = build_benchmark.expected_of(case["nhan"])
        counts["passed"] += int(not grade.reasons(output, expected, citations))
        findings = (grade.extract_json(output) or {}).get("ket_qua", {})
        for group in grade.GROUPS:
            counts[group] += int(findings.get(group, {}).get("trang_thai") == case["nhan"][group])
        counts["calls"] += run["model_calls"]
        for name in ("tokens_in", "tokens_out"):
            counts[name] += run[name] or 0
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("hybrid", "rule"), required=True)
    parser.add_argument("--check", action="store_true", help="Chỉ kiểm tra cách chia bộ, không chấm.")
    args = parser.parse_args()
    items = select(build_benchmark.load_cases().values(), {row["id"] for row in run_eval.load_items()})
    if args.check:
        print("10 ca holdout riêng biệt. Chưa gọi model hoặc chấm điểm.")
        return
    if RESULT.exists():
        parser.exit(1, "Đã có kết quả holdout. Giữ nguyên lượt đánh giá cuối.\\n")
    os.environ["LEXFLOW_MODE"] = args.mode
    answer, tracing = run_eval.load_answer()
    import ai
    if args.mode == "hybrid" and (ai.MODEL_PROVIDER == "fake" or not ai.API_KEY or not ai.MODEL_NAME):
        parser.error("Cần cấu hình nhà cung cấp, model và API key thật.")
    files = sorted((HERE.parent / "codebase").rglob("*.py"))
    version = hashlib.sha256(b"".join(f.name.encode() + f.read_bytes() for f in files)).hexdigest()
    summary = {"mode": args.mode, "total": len(items), "code_sha256": version}
    if args.mode == "hybrid":
        summary.update(provider=ai.MODEL_PROVIDER, models=[ai.MODEL_NAME, ai.verify_model()])
    summary.update(score(items, answer, tracing))
    with RESULT.open("x", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
