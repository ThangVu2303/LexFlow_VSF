"""Run the frozen dev benchmark locally and compare each group with the case labels."""
import csv
import os
from collections import Counter
from pathlib import Path

import build_benchmark
import grade
import run_eval


def validate(rows, cases):
    reference = [build_benchmark.row_of(cases[key]) for key in build_benchmark.SELECTED]
    reference.extend(dict(item, expected="tu_choi=true", type="tu_choi")
                     for item in build_benchmark.TU_DO)
    expected = {row["id"]: row for row in reference}
    if len(rows) != len(expected) or len({row["id"] for row in rows}) != len(rows):
        raise ValueError("Số câu hoặc mã case không khớp bộ gốc.")
    for row in rows:
        key = row["id"]
        if row != expected.get(key):
            raise ValueError(f"{key} khác dữ liệu nguồn hoặc nhãn gốc.")
        if key in cases:
            labels = cases[key]["nhan"]
            codes = set().union(*(labels["can_cu_theo_nhom"][g] for g in grade.GROUPS))
            if codes != set(labels["can_cu"]):
                raise ValueError(f"{key} có căn cứ không nhất quán giữa các nhóm.")


def main():
    os.environ["LEXFLOW_MODE"] = "rule"
    rows = run_eval.load_items()
    cases = build_benchmark.load_cases()
    validate(rows, cases)
    answer, tracing = run_eval.load_answer()
    citations = grade.load_citations()
    tags = grade.load_tags()
    counts = Counter()
    metrics = {name: [] for name in grade.METRICS}
    report = []
    for row in rows:
        key = row["id"]
        run, _ = run_eval.call_case(answer, tracing, key, row["input"])
        if run["error"] or run["model_calls"]:
            raise RuntimeError(f"{key}: {run['error'] or 'Có lời gọi model trong chế độ rule'}")
        output = run["output"]
        reasons = grade.reasons(output, row["expected"], citations)
        values = grade.metrics(output, row["expected"], tags.get(key), row["type"], citations)
        for name, value in values.items():
            if value is not None:
                metrics[name].append(value)
        expected = grade.parse_expected(row["expected"])
        actual = grade.extract_json(output) or {}
        record = {"id": key, "type": row["type"], "source": row["source"],
                  "pass": int(not reasons), "ghi_chu": " | ".join(reasons)}
        counts["pass"] += not reasons
        if not expected["tu_choi"]:
            counts["cases"] += 1
            states_ok = True
            findings = actual.get("ket_qua", {})
            for group in grade.GROUPS:
                item = findings.get(group, {})
                state = item.get("trang_thai")
                correct = state == expected[group] and not actual.get("tu_choi")
                counts[group] += correct
                states_ok &= correct
                record[group + "_expected"] = expected[group]
                record[group + "_actual"] = state
                codes = cases[key]["nhan"]["can_cu_theo_nhom"][group]
                record[group + "_codes_expected"] = "|".join(sorted(codes))
                record[group + "_codes_actual"] = "|".join(sorted(item.get("can_cu", [])))
                counts[group + "_codes"] += set(codes) == set(item.get("can_cu", []))
            counts["all"] += states_ok
            record["nhom_expected"] = "|".join(sorted(expected["nhom"]))
            record["nhom_actual"] = "|".join(sorted(findings.get("C3", {}).get("nhom_nhay_cam", [])))
        else:
            record["tu_choi_expected"] = True
            record["tu_choi_actual"] = actual.get("tu_choi")
        report.append(record)

    path = Path(__file__).with_name("core-rule.csv")
    fields = list(dict.fromkeys(field for record in report for field in record))
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(report)
    print(f"Đạt toàn bộ tiêu chí gốc: {counts['pass']}/{len(rows)}")
    for group in grade.GROUPS:
        print(f"{group}: trạng thái {counts[group]}/{counts['cases']}, "
              f"căn cứ {counts[group + '_codes']}/{counts['cases']}")
    print(f"Đúng đồng thời C1–C3: {counts['all']}/{counts['cases']}")
    for name, values in metrics.items():
        print(f"{name}: {sum(values)}/{len(values)}")
    print(path)


if __name__ == "__main__":
    main()
