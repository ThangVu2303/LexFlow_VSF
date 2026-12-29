"""Evaluate the 100 scenarios with the four original metrics only."""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
import os
import tempfile
import time
from pathlib import Path

import build_benchmark
import grade
import run_eval
import repo_run

HERE = Path(__file__).resolve().parent


def load():
    rows = [json.loads(line) for line in (HERE / "benchmark-100.jsonl").read_text(encoding="utf8").splitlines()]
    known = grade.load_citations()
    old = build_benchmark.load_cases()
    ids = set(old)
    seen = {json.dumps({k:v for k,v in c.items() if k not in ("id", "nhan")}, sort_keys=True)
            for c in old.values()}
    counts = Counter()
    if len(rows) != 100:
        raise ValueError("Cần đủ 100 ca")
    for row in rows:
        data = row["input"]
        key = json.dumps(data, sort_keys=True)
        expected = grade.parse_expected(row["expected"])
        if key in seen or row["id"] in ids or not expected["can_cu"] <= known:
            raise ValueError(row["id"])
        if set(data) != {"schema", "mo_ta", "loai_hinh", "so_chu_the_luy_ke", "code"}:
            raise ValueError("Sai cấu trúc đầu vào " + row["id"])
        seen.add(key)
        ids.add(row["id"])
        row["type"] = build_benchmark.TYPE_BY_TAG[row["tag"]]
        values = grade.metrics("```json\n{}\n```", row["expected"], row["tag"], row["type"], known)
        counts.update(name for name,val in values.items() if val is not None)
    print("100 ca", dict(Counter(r["group"] for r in rows)))
    print({k: counts[k] for k in grade.METRICS})
    return rows


def checkpoint(path, results, tags=None):
    # Only replace a valid checkpoint after the entire new CSV is written.
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, suffix=".tmp") as f:
        temp = Path(f.name)
    try:
        run_eval.write_csv(str(temp), list(results[0]), results)
        score = grade.grade_file(str(temp), tags=tags) if tags else None
        # Windows sync/indexing can temporarily lock a checkpoint. Retry the file
        # operation only, without invoking the model or appending trace events again.
        for attempt in range(7):
            try:
                os.replace(temp, path)
                break
            except PermissionError:
                if attempt == 6:
                    raise
                time.sleep(0.05 * 2 ** attempt)
        return score
    finally:
        temp.unlink(missing_ok=True)


def restore(path, rows, mode, models):
    if not path.name.endswith("-" + mode + ".csv"):
        raise SystemExit("Tệp không khớp chế độ đã chọn.")
    results = run_eval.read_csv(str(path))[1]
    if len(results) > len(rows):
        raise SystemExit("Số dòng kết quả không hợp lệ.")
    for old, row in zip(results, rows):
        if (any(old.get(k) != row[k] for k in ("id", "expected", "type", "tag"))
                or old.get("error") or not grade.extract_json(old.get("output"))
                or set(filter(None, old.get("model", "").split(", "))) - models):
            raise SystemExit("Kết quả hoặc model không khớp ở " + row["id"])
    return results


def run_header(rows, mode, ai):
    engine = hashlib.sha256()
    for file in sorted((repo_run.repo.ROOT / "codebase").rglob("*.py")):
        engine.update(file.read_bytes())
    return dict(kind="bench", **repo_run.analysis_settings(), mode=mode, engine=engine.hexdigest(),
                dataset=hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest(),
                provider=ai.MODEL_PROVIDER if mode == "hybrid" else None,
                max_tokens=ai.MODEL_MAX_TOKENS if mode == "hybrid" else None,
                temperature=ai.MODEL_TEMPERATURE if mode == "hybrid" else None,
                models=[ai.MODEL_NAME, ai.verify_model()] if mode == "hybrid" else [])


def append_trace(path, entries):
    with path.open("a", encoding="utf8") as stream:
        for event in entries:
            stream.write(json.dumps(event, ensure_ascii=False) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def resume_trace(path, header, results):
    if not path.exists():
        raise SystemExit("Thiếu trace của lượt đo. Dùng lượt mới để tránh trộn kết quả phiên bản cũ.")
    events = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    if not events or events[0] != header:
        raise SystemExit("Phiên bản, bộ dữ liệu hoặc cấu hình model đã thay đổi.")
    completed = [e["case"] for e in events if e["kind"] == "case" and e["ok"]]
    if completed != [r["id"] for r in results]:
        raise SystemExit("CSV không khớp trace. Kiểm tra tệp trước khi tiếp tục.")


def save_summary(path, results, result):
    events = [json.loads(line) for line in path.with_suffix(".jsonl").read_text(encoding="utf8").splitlines()]
    models = [e for e in events if e["kind"] == "model"]
    decisions = [e for e in events if e["kind"] == "decision"]
    costs = [e.get("cost_usd") for e in models]
    known = [cost for cost in costs if cost not in ("", None)]
    total = repo_run.total_cost(costs) if costs else "0"
    summary = dict(events[0], total=len(results), passed=result["passed"], metrics=result["metrics"],
                   excluded=result["loai"], model_calls=len(models),
                   failed_cases_retried=sum(e["kind"] == "case" and not e["ok"] for e in events),
                   tokens_in=sum(e.get("tokens_in", 0) for e in models),
                   tokens_out=sum(e.get("tokens_out", 0) for e in models),
                   seconds=round(sum(e["seconds"] for e in events if e["kind"] == "case"), 3),
                   cost_usd=total or None, known_cost_usd=repo_run.total_cost(known) or "0",
                   missing_cost=len(costs)-len(known),
                   verification_methods=Counter(e["method"] for e in decisions),
                   evidence_gaps=Counter(e["gap"] for e in decisions if e.get("gap")),
                   omitted_stages=Counter(s for e in decisions for s in e.get("omitted_stages", [])))
    summary.pop("kind")
    path.with_suffix(".json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf8")
    print("Chi phí USD", total or "chưa đủ dữ liệu", "· Số lần gọi thiếu chi phí", summary["missing_cost"])


def main():
    cli = argparse.ArgumentParser()
    opts = cli.add_mutually_exclusive_group(required=True)
    opts.add_argument("--check", action="store_true")
    opts.add_argument("--mode", choices=["rule", "hybrid"])
    cli.add_argument("--resume", type=Path, help="CSV của lượt đang dở")
    cli.add_argument("--wait", type=float, default=0, help="Số giây nghỉ giữa các ca mới")
    args = cli.parse_args()
    rows = load()
    if args.wait < 0 or (args.check and args.resume):
        cli.error("Cần --mode khi chạy tiếp và --wait không âm.")
    if args.check:
        return
    os.environ["LEXFLOW_MODE"] = args.mode
    answer, tracing = run_eval.load_answer()
    import ai
    if args.mode == "hybrid" and (ai.MODEL_PROVIDER == "fake" or not ai.MODEL_NAME or not ai.API_KEY):
        cli.error("Thiếu cấu hình model thật")
    folder = HERE / "results-100"
    folder.mkdir(exist_ok=True)
    path = args.resume or folder / (datetime.now().strftime("%Y%m%d-%H%M%S-%f-") + args.mode + ".csv")
    models = {ai.MODEL_NAME, ai.verify_model()} if args.mode == "hybrid" else set()
    results = restore(path, rows, args.mode, models) if args.resume else []
    trace = path.with_suffix(".jsonl")
    header = run_header(rows, args.mode, ai)
    if args.resume:
        resume_trace(trace, header, results)
    else:
        append_trace(trace, [header])
    print(f"{path} · Đã lưu {len(results)}/{len(rows)} ca", flush=True)
    for i, row in enumerate(rows[len(results):]):
        if i and args.wait:
            time.sleep(args.wait)
        run, events = run_eval.call_case(answer, tracing, row["id"], json.dumps(row["input"], ensure_ascii=False))
        filtered = repo_run.safe_events(events)
        costs = [e.get("cost_usd") for e in filtered if e["kind"] == "model"]
        run["cost_usd"] = repo_run.total_cost(costs) if costs else "0"
        run["gaps"] = "|".join(e["gap"] for e in filtered if e.get("gap"))
        filtered.append(dict(kind="case", ok=not run["error"], seconds=run["latency_s"]))
        append_trace(trace, [dict(e, case=row["id"]) for e in filtered])
        if run["error"]:
            detail = ai.mask_key(run["error"])[:400]
            if not results and not path.exists():
                # Allow resuming even when the first case failed after a paid call.
                run_eval.write_csv(str(path), [*run, "id", "expected", "type", "tag", "ghi_chu", "pass"], [])
            hint = f'Chạy tiếp với --resume "{path}"'
            raise SystemExit(f"Lỗi tại {row['id']} · {detail}\n{hint}")
        results.append(dict(run, id=row["id"], expected=row["expected"], type=row["type"],
                            tag=row["tag"], ghi_chu="", **{"pass":""}))
        checkpoint(path, results)
        print(row["id"], flush=True)
    result = checkpoint(path, results, {r["id"]:r["tag"] for r in rows})
    save_summary(path, results, result)
    for name in grade.METRICS:
        print(grade._metric_line(name, *result["metrics"][name], result["loai"][name]))
    print(path)


if __name__ == "__main__":
    main()
