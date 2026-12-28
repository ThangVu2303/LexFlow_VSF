"""Compare official or local runs without changing them. Regrade against the frozen labels."""
import argparse
import json
import grade
import run_eval


def ratio(num, denominator):
    return round(num / denominator, 4) if denominator else None


def measure(rows):
    citations = grade.load_citations()
    passed = set()
    tp = fp = fn = reviews = valid = errors = checked = grounded = 0
    tokens = seconds = 0
    for row in rows:
        tokens += sum(int(row.get(k) or 0) for k in ("tokens_in", "tokens_out"))
        seconds += float(row.get("latency_s") or 0)
        if row.get("error"):
            errors += 1
            continue
        if grade.is_pass(row["output"], row["expected"], citations):
            passed.add(row["id"])
        expected = grade.parse_expected(row["expected"])
        if expected["tu_choi"]:
            continue
        finding = (grade.extract_json(row["output"]) or {}).get("ket_qua", {}).get("C1", {})
        state = finding.get("trang_thai")
        valid += bool(state)
        positive, predicted = expected["C1"] == "KICH_HOAT", state == "KICH_HOAT"
        tp += positive and predicted
        fp += not positive and predicted
        fn += positive and not predicted
        reviews += state == "CAN_LUAT_SU"
        for evidence in finding.get("bang_chung", []):
            status = evidence.get("evidence_status")
            if status and status != "NO_PERSONAL_DATA":
                checked += 1
                grounded += status == "VERIFIED"
    return dict(passed=len(passed), total=len(rows), errors=errors, error_rate=ratio(errors,len(rows)),
                c1_tp=tp, c1_fp=fp, c1_fn=fn, precision=ratio(tp,tp+fp), recall=ratio(tp,tp+fn),
                f1=ratio(2*tp,2*tp+fp+fn), false_negative_rate=ratio(fn,tp+fn),
                review_rate=ratio(reviews,valid), verified_evidence_share=ratio(grounded,checked),
                tokens=tokens, seconds=round(seconds,3)), passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()
    previous = reference = None
    for path in args.paths:
        _, rows, _ = run_eval.read_csv(path)
        identity = {r["id"]: (r["input"], r["expected"], r["pass_criterion"]) for r in rows}
        if not rows or len(identity) != len(rows) or (reference is not None and identity != reference):
            parser.error("Cần cùng bộ câu hỏi và tiêu chí chấm, mỗi ID đúng một lần.")
        reference = identity
        metrics, passed = measure(rows)
        print(path, json.dumps(metrics))
        if previous is not None:
            print("New passes", sorted(passed-previous), "New failures", sorted(previous-passed))
        previous = passed


if __name__ == "__main__":
    main()
