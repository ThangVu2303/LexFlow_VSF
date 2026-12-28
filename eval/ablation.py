"""Compare analyzers on dev cases. Does not allocate or overwrite run-N files."""
import argparse
import json
import os
from pathlib import Path
from datetime import datetime
import run_eval
from compare_runs import measure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["rule","hybrid"], default="rule")
    parser.add_argument("--analyzer", choices=["regex","ast","hybrid","all"], default="all")
    parser.add_argument("--context", action="store_true", help="Local C1/C2 pairs only")
    args = parser.parse_args()
    if args.context and args.mode != "rule":
        parser.error("--context only supports rule mode")
    os.environ["LEXFLOW_MODE"] = args.mode
    os.environ["AST_ENABLED"] = "true"
    answer, tracing = run_eval.load_answer()
    items = (run_eval.read_csv(str(Path(__file__).with_name("benchmark-context.csv")))[1]
             if args.context else run_eval.load_items())
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    for engine in (["regex", "ast", "hybrid"] if args.analyzer == "all" else [args.analyzer]):
        os.environ["LEXFLOW_ANALYZER"] = engine
        rows = []
        for item in items:
            row, _ = run_eval.call_case(answer, tracing, item["id"], item["input"])
            if args.mode == "rule" and row["model_calls"]:
                raise RuntimeError("Unexpected model call in rule mode")
            rows.append(dict(item, **row))
        if args.context:
            import grade
            failed = []
            for row in rows:
                findings = (grade.extract_json(row["output"]) or {}).get("ket_qua", {})
                if row["error"] or any(findings.get(g, {}).get("trang_thai") != row[g] for g in ("C1", "C2")):
                    failed.append(row["id"])
            print(engine, len(rows)-len(failed), "/", len(rows), "failed:", failed)
            continue
        metrics, _ = measure(rows)
        print(engine, json.dumps(metrics))
        if metrics["errors"]:
            raise RuntimeError("Execution failed: " + next(r["error"] for r in rows if r["error"]))
        if args.mode == "hybrid" and run_eval.looks_mock(rows):
            raise RuntimeError("Hybrid evaluation needs configured models.")
        output = Path(__file__).with_name(f"ablation-{args.mode}-{engine}-{stamp}.csv")
        run_eval.write_csv(output,run_eval.OUT_COLS,rows)


if __name__ == "__main__":
    main()
