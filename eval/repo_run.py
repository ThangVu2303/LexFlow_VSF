"""Adapt verified repository contexts to the existing numbered Hybrid runs."""
import csv
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import zipfile

import grade
import repository as repo
import run_eval
import agent
import ai
import analysis

EXTRA = ["cost_usd", "C1", "C2", "C3", "C1_ok", "C2_ok", "C3_ok"]


def prepare(items, mode):
    """Validate all sources before the first paid call, including for --try."""
    engine_mode = "rule" if mode == "rule" else "hybrid"
    if mode != "fake" and agent._mode() != engine_mode:
        raise SystemExit("Đặt LEXFLOW_MODE=hybrid. Để chạy offline dùng python eval/repository.py --full.")
    cases = repo.corpus()
    indexed = [{k: str(v) for k, v in repo.index_row(c).items()} for c in cases]
    with repo.INDEX.open(encoding="utf-8-sig", newline="") as f:
        if list(csv.DictReader(f)) != indexed:
            raise SystemExit("benchmark-repository.csv lệch corpus. Dừng trước khi gọi model.")
    archives, contexts, hashes, counts = {}, {}, {}, {}
    rows = []
    original = {r["id"]: r for r in items}
    for case in cases:
        key, cid = repo.repo(case), case["id"]
        try:
            if key not in archives:
                if not (repo.LOCAL / (key + ".json")).is_file():
                    raise ValueError("thiếu JSON chứa SHA-256")
                snapshot = repo.archive(key)
                if not snapshot:
                    raise ValueError("thiếu ZIP")
                hashes[key], archives[key] = snapshot
            mapping, _ = repo.match(case, archives[key])
            files = repo.closure(archives[key], mapping.values())
        except (ValueError, KeyError, OSError, zipfile.BadZipFile) as exc:
            raise SystemExit(f"{key} / {cid}: {exc}. Dừng trước khi gọi model.") from exc
        ref = "repository:" + cid
        inp = {k: v for k, v in case.items() if k not in ("id", "nhan", "code")}
        contexts[ref] = inp, files, set(mapping.values())
        counts[cid] = len(files)
        rows.append(dict(original[cid], input=ref))

    def answer(ref):
        inp, files, entries = contexts[ref]
        ctx = repo.tools._context(inp, files, repo.scanner.columns_from_case(inp), entries=entries)
        return agent._pipeline(ctx, engine_mode)

    print(f"Đã kiểm {len(rows)} ca, {sum(len(c['code']) for c in cases)} dòng, {len(hashes)} ZIP.")
    return rows, answer, dict(dataset="repository", sha256=hashes, files=counts,
                              provider=ai.MODEL_PROVIDER, mode=engine_mode,
                              model=ai.MODEL_NAME, verify_model=ai.verify_model(), **analysis_settings())


def analysis_settings():
    return dict(analysis_version=11, analyzer=analysis.mode(),
                generic_ast_mb=analysis.limit("GENERIC_AST_MAX_MB", 32, 256),
                fragments=analysis.limit("EVIDENCE_MAX_FRAGMENTS", 12, 32),
                expand=analysis.enabled("CONTEXT_EXPANSION_ENABLED"),
                second_pass=analysis.enabled("AI_SECOND_PASS_ENABLED"),
                graph_depth=analysis.limit("CALL_GRAPH_DEPTH", 16, 48),
                graph_paths=analysis.limit("CALL_GRAPH_PATHS", 8, 64),
                flow_depth=analysis.limit("DATA_FLOW_MAX_DEPTH", 24, 48),
                complex_depth=analysis.limit("DATA_FLOW_MAX_DEPTH", 32, 48),
                flow_paths=analysis.limit("DATA_FLOW_MAX_PATHS", 50, 250),
                complex_paths=analysis.limit("DATA_FLOW_MAX_PATHS", 90, 250),
                verification_budget=repo.tools.MAX_STEPS)


def total_cost(values):
    values = list(values)
    if not values or any(v is None or v == "" for v in values):
        return ""
    try:
        total = sum(Decimal(str(v)) for v in values)
        return format(total, "f") if total.is_finite() else ""
    except InvalidOperation:
        return ""


def marks(row):
    expected = grade.parse_expected(row["expected"])
    states = grade._view(grade.extract_json(row["output"]) or {})["states"]
    reasons = grade.reasons(row["output"], row["expected"], grade.load_citations())
    result = {"pass": int(not row["error"] and not reasons), "ghi_chu": row["error"] or " | ".join(reasons)}
    for g in grade.GROUPS:
        result[g] = states[g]
        result[g + "_ok"] = int(not row["error"] and states[g] == expected[g])
    return result


def record(row, events):
    """Keep metrics and decision fields. Omit prompt text, source paths and third-party code."""
    row["cost_usd"] = total_cost(e.get("cost_usd") for e in events if e["kind"] == "model")
    if row["error"]:
        # Exceptions may embed provider responses or local file paths.
        import re
        error = ai.mask_key(row["error"])
        code = re.search(r"\bHTTP(?: Error)?\s*:?\s*(\d{3})\b", error, re.I)
        category = error.partition(":")[0]
        row["error"] = (category if re.fullmatch(r"[A-Za-z]{1,48}Error", category) else "RunError")
        if code:
            row["error"] += " HTTP " + code[1]
    row.update(marks(row))
    obj = grade.extract_json(row["output"])
    if obj:
        clean = {}
        for group, finding in obj.get("ket_qua", {}).items():
            clean[group] = {k: finding[k] for k in ("trang_thai", "can_cu", "nhom_nhay_cam", "review_type", "next_action")
                            if k in finding}
        # Keep aggregate scores compatible with V6. No raw hostnames in shared outputs.
        import re
        if "C1" in clean:
            clean["C1"]["flows"] = [flow for flow in obj["ket_qua"]["C1"].get("flows", [])
                                    if re.fullmatch(r"dest_[0-9]+", str(flow.get("endpoint_id")))]
        result = {"tu_choi": obj.get("tu_choi", False), "ket_qua": clean, "che_do": "hybrid"}
        row["output"] = "```json\n" + json.dumps(result, ensure_ascii=False) + "\n```"
    else:
        row["output"] = ""
    return safe_events(events)


def safe_events(events):
    """Only fixed diagnostic keys, no source code, prompts or raw errors."""
    allowed = {"kind", "name", "model", "tokens_in", "tokens_out", "cost_usd", "latency_s"}
    diagnostics = {"control_flags", "evidence_stages", "omitted_stages", "contact_proof", "part_count",
                   "retry_skipped", "service_identity", "flow_role", "endpoint_id", "database_link", "payload_flags", "first_gap", "gap", "reused",
                   "sink_id", "rank", "score", "factors", "flags", "distance", "selected", "reason",
                   "method", "evidence_status", "second_pass", "fragments", "request_link"}
    filtered = []
    for event in events:
        if event["kind"] not in {"tool", "model", "decision"}:
            continue
        keys = allowed | diagnostics if event["kind"] == "decision" else allowed
        clean = {k: v for k, v in event.items() if k in keys}
        if event.get("error"):
            clean["error"] = "failed"
        filtered.append(clean)
    return filtered


def report(rows, path):
    path = Path(path)
    metrics = ["pass", "C1_ok", "C2_ok", "C3_ok"]
    def summary(data):
        return {k: sum(int(r[k]) for r in data) for k in metrics}

    result = dict(total=len(rows), correct=summary(rows), errors=sum(bool(r["error"]) for r in rows),
                  tokens_in=sum(r["tokens_in"] for r in rows), tokens_out=sum(r["tokens_out"] for r in rows),
                  latency_s=round(sum(r["latency_s"] for r in rows), 3),
                  cost_usd=total_cost(r["cost_usd"] for r in rows) or None)
    baseline = path.with_name("run-4.csv")
    if baseline.exists() and baseline != path:
        ids = {r["id"] for r in rows}
        old = [r for r in run_eval.read_csv(str(baseline))[1] if r["id"] in ids]
        frozen = {r["id"]: r for r in run_eval.load_items()}
        if (len(old) == len(ids) and {r["id"] for r in old} == ids
                and all(r[k] == frozen[r["id"]][k] for r in old for k in ("input", "expected"))):
            scores = {r["id"]: marks(r) for r in old}
            result["run_4_correct"] = summary(scores.values())
            result["changes"] = {r["id"]: {k: [scores[r["id"]][k], r[k]] for k in metrics
                                            if scores[r["id"]][k] != r[k]} for r in rows}
        else:
            print("Bỏ so sánh vì lần 4 không khớp ID, đầu vào hoặc nhãn.")
    for number in (5, 6, 7, 8):
        baseline = path.with_name(f"run-{number}.csv")
        if not baseline.exists() or baseline == path:
            continue
        old = run_eval.read_csv(str(baseline))[1]
        expected = {r["id"]: r["expected"] for r in rows}
        if (len(old) == len(rows) and {r["id"]: r["expected"] for r in old} == expected
                and all(r["input"] == "repository:" + r["id"] for r in old)):
            previous = {r["id"]: marks(r) for r in old}
            result[f"run_{number}_correct"] = summary(previous.values())
            result[f"changes_vs_run_{number}"] = {
                r["id"]: {k: [previous[r["id"]][k], r[k]] for k in metrics
                          if previous[r["id"]][k] != r[k]} for r in rows}
    from collections import Counter
    events = (Path(run_eval.TRACES) / (path.stem + ".jsonl")).read_text(encoding="utf8").splitlines()
    decisions = [e for e in map(json.loads, events) if e["kind"] == "decision"]
    result["evidence_gaps"] = dict(Counter(e["gap"] for e in decisions if e.get("gap")))
    result["verification_methods"] = dict(Counter(e["method"] for e in decisions))
    result["second_pass"] = {
        "attempted": sum(bool(e.get("second_pass")) for e in decisions),
        "resolved": sum(bool(e.get("second_pass")) and not e.get("gap") for e in decisions),
        "skipped_no_new_evidence": sum(e.get("retry_skipped") == "no_relevant_evidence" for e in decisions),
    }
    result["coverage"] = {}
    for row in rows:
        subset = [e for e in decisions if e["case"] == row["id"]]
        result["coverage"][row["id"]] = {
            "checked": sum(bool(e["selected"]) for e in subset),
            "unreachable": sum(e["reason"] == "unreachable" for e in subset),
            "budget_skips": sum(e["reason"] == "budget" for e in subset),
            "unresolved": sum(bool(e.get("gap")) for e in subset)}

    result["flow_states"] = {}
    for row in rows:
        c1 = (grade.extract_json(row["output"]) or {}).get("ket_qua", {}).get("C1", {})
        result["flow_states"][row["id"]] = [
            [f["endpoint_id"], f["role"], f["trang_thai"], f["pending"]] for f in c1.get("flows", [])]
    result["metrics"] = {}
    tags = grade.load_tags()
    for row in rows:
        values = grade.metrics(row["output"], row["expected"], tags.get(row["id"]), row["type"])
        for key, value in values.items():
            counts = result["metrics"].setdefault(key, {"count": 0, "total": 0})
            if value is not None:
                counts["count"] += value
                counts["total"] += 1
    target = path.with_suffix(".repository.json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("Tổng hợp", run_eval.rel(str(target)))
