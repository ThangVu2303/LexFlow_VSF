"""Offline repository benchmark. Keep source, paths, and raw outputs under ignored data/corpus/."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
import zipfile
from collections import defaultdict

import build_benchmark
import grade
import run_eval

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / "data/corpus"
INDEX = ROOT / "eval/benchmark-repository.csv"
sys.path.insert(0, str(ROOT / "codebase"))
import scanner
import tools
import legal
from analysis.parser import parse, walk, field, text
from analysis.symbols import Index


def corpus():
    source = ROOT / "data/cases/corpus_cases.jsonl"
    cases = [json.loads(line) for line in source.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    frozen = {r["id"]: r for r in run_eval.load_items() if r["id"].startswith("dt-")}
    if len(cases) != 12 or {c["id"] for c in cases} != set(frozen):
        raise ValueError("Corpus IDs differ from the original benchmark")
    for case in cases:
        if build_benchmark.row_of(case) != frozen[case["id"]]:
            raise ValueError("Input or label changed: " + case["id"])
    return cases


def repo(case):
    return case["nhan"]["nguon"].split("/")[-1]


def archive(key, *, directory=None, selected=None):
    directory = directory or LOCAL
    path = directory / (key + ".zip")
    if not path.exists():
        return None
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    meta = directory / (key + ".json")
    if meta.exists() and json.loads(meta.read_text(encoding="utf8"))["sha256"] != digest:
        raise ValueError(f"{key}: archive hash mismatch")
    files = {}
    with zipfile.ZipFile(path) as z:
        entries = [e for e in z.infolist() if not e.is_dir()]
        if len(entries) > 50000 or sum(e.file_size for e in entries) > 1024**3:
            raise ValueError("Snapshot too large")
        prefix = {e.filename.split("/")[0] for e in entries}
        wrapped = len(prefix) == 1 and all("/" in e.filename for e in entries)
        for e in entries:
            name = e.filename.split("/", 1)[1] if wrapped else e.filename
            p = PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts or "\\" in name or name in files:
                raise ValueError("Unsafe or duplicate archive path")
            if selected is not None and name not in selected:
                continue
            if any(x in scanner.SKIP_DIRS for x in p.parts) or not name.endswith(scanner.EXTS):
                continue
            if p.name in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock") or p.name.startswith(".env"):
                continue
            if e.file_size > scanner.MAX_BYTES:
                raise ValueError(f"{key}: oversized source, review AST_MAX_FILE_SIZE_KB")
            files[name] = z.read(e).decode("utf-8-sig")
    return digest, files


def match(case, files):
    """All lines from a given anonymized file must match ONE actual file at their recorded positions."""
    by_path = defaultdict(list)
    for row in case["code"]:
        by_path[row["file"]].append(row)
    mapping, kinds = {}, []
    for alias, rows in by_path.items():
        candidates = [alias] if alias in files else [p for p in files if p.endswith(PurePosixPath(alias).suffix)]
        hits = []
        for path in candidates:
            lines = files[path].splitlines()
            matches = []
            for row in rows:
                line = row["line"]
                if not 1 <= line <= len(lines):
                    break
                actual = lines[line-1].strip()
                expected = row["text"].strip()
                if actual == expected:
                    matches.append("exact")
                elif path.endswith(".sql") and re.sub(r"(?i)^(INSERT INTO )[\w]+\.", r"\1", actual) == expected:
                    matches.append("schema_prefix")
                elif alias != path and re.sub(r"""(\.from\(["'])\w+""", r"\1TABLE", actual) == re.sub(
                        r"""(\.from\(["'])\w+""", r"\1TABLE", expected) and ".from(" in expected:
                    matches.append("table_alias")
                else:
                    break
            if len(matches) == len(rows):
                hits.append((path, matches))
        if len(hits) != 1:
            raise ValueError(f"{case['id']}: {alias} has {len(hits)} matches")
        mapping[alias] = hits[0][0]
        kinds.extend(hits[0][1])
    return mapping, kinds


def closure(files, seeds):
    """Include entire seed files and local JS/TS imports, without loading package code."""
    chosen = {}
    todo = list(seeds)
    resolver = Index({})
    resolver.trees = files
    while todo:
        path = todo.pop()
        if path in chosen:
            continue
        chosen[path] = files[path]
        tree = parse(path, files[path])
        if not tree:
            continue
        for node in walk(tree.root_node):
            source = None
            if node.type in ("import_statement", "export_statement"):
                source = field(node, "source")
            elif node.type == "call_expression" and text(field(node, "function")) in ("import", "require"):
                group = field(node, "arguments")
                if group and group.named_children:
                    source = group.named_children[0]
            if source and source.type == "string":
                resolved = resolver.module(path, text(source)[1:-1])
                if resolved and resolved not in chosen:
                    todo.append(resolved)
    return chosen


def evaluate(case, files, entries=None):
    # Keep the annotated schema, business assumptions and metadata fixed. Pass no labels or IDs.
    inp = {k:v for k,v in case.items() if k not in ("id","nhan","code")}
    ctx = tools._context(inp, files, scanner.columns_from_case(inp), entries=entries)
    summary, findings = analyze(ctx)
    expected = build_benchmark.expected_of(case["nhan"])
    output = "```json\n" + json.dumps({"tu_choi":False,"ket_qua":findings}) + "\n```"
    reasons = grade.reasons(output, expected, grade.load_citations())
    return dict(summary, passed=not reasons, reasons=reasons)


def analyze(ctx):
    inp = ctx["case"]
    labels = tools.classify_columns(ctx["columns"], inp.get("mo_ta") or "", "rule")
    personal = legal.sensitive_groups() | {"pii_co_ban"}
    paths = tools.verify_paths(ctx["sinks"], [c for c in labels if c["nhom"] in personal and c["do_tin_cay"] >= 0.5], "rule")
    findings = tools.apply_rules(inp, labels, paths, ctx["consent"])
    return {
        "states": {g: findings[g]["trang_thai"] for g in grade.GROUPS},
        "sinks": len(paths), "ast": sum("ast" in p["sink"] for p in paths),
        "files": len(ctx["files"]), "columns": len(labels),
    }, findings


def index_row(case):
    return dict(id=case["id"],repo=repo(case),anchors=len(case["code"]),
                   entry_files="|".join(sorted({r["file"] for r in case["code"]})),
                   expected=build_benchmark.expected_of(case["nhan"]))


def run(args):
    os.environ["LEXFLOW_MODE"] = "rule"
    os.environ["LEXFLOW_ANALYZER"] = args.analyzer
    os.environ["AST_ENABLED"] = "true"
    cases = corpus()
    keys = sorted({repo(c) for c in cases})
    sources = {key:archive(key) for key in keys}
    report = {"engine":args.analyzer,"archives":{}, "cases":{}, "synthetic":{}}
    for key, snapshot in sources.items():
        if snapshot is None:
            print(key, "MISSING")
            continue
        digest, files = snapshot
        report["archives"][key] = {"sha256":digest,"files":len(files)}
        if args.full:
            ctx = tools.repo_context(files, key)
            summary, _ = analyze(ctx)
            report["archives"][key].update(summary)
        print(key,report["archives"][key])
    rows = []
    for case in cases:
        key, cid = repo(case), case["id"]
        row = index_row(case)
        rows.append(row)
        if sources[key]:
            files = sources[key][1]
            mapping,kinds = match(case,files)
            selected = closure(files,mapping.values())
            res = evaluate(case, selected, set(mapping.values()))
            report["cases"][cid] = dict(res, mapping=mapping, checks=kinds, paths=sorted(selected))
            print(cid,len(kinds),"anchors",len(selected),"files","PASS" if res["passed"] else res["reasons"])
        if args.synthetic:
            demo = ROOT / "eval/repository-fixtures" / cid
            if demo.is_dir():
                report["synthetic"][cid] = evaluate(case,scanner.load_repo(str(demo)))
    if args.build:
        with INDEX.open("w",encoding="utf8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    else:
        with INDEX.open(encoding="utf8") as f:
            if list(csv.DictReader(f)) != [{k:str(v) for k,v in row.items()} for row in rows]:
                raise ValueError("Benchmark index drift")
    LOCAL.mkdir(parents=True,exist_ok=True)
    for key, info in report["archives"].items():
        meta = LOCAL / (key + ".json")
        if not meta.exists():
            meta.write_text(json.dumps({"sha256": info["sha256"]}), encoding="utf8")
    for kind in ("cases","synthetic"):
        if report[kind]:
            print(kind, sum(x["passed"] for x in report[kind].values()),"/",len(report[kind]))
    report["missing_cases"] = [r["id"] for r in rows if r["id"] not in report["cases"]]
    report["complete"] = not report["missing_cases"]
    print("Verified coverage",len(report["cases"]),"/",len(rows))
    output = getattr(args, "output_name", None) or ("benchmark-"+args.analyzer+".json")
    if not re.fullmatch(r"benchmark-[a-zA-Z0-9-]+\.json", output):
        raise ValueError("Expected a local benchmark-*.json filename")
    (LOCAL / output).write_text(
        json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
    return int(len(report["cases"]) != len(rows) and not args.allow_partial)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-name", help="Local benchmark-*.json file under data/corpus")
    parser.add_argument("--full",action="store_true",help="Analyze all supported files in each available snapshot")
    parser.add_argument("--build",action="store_true",help="Regenerate the anonymized case index")
    parser.add_argument("--allow-partial",action="store_true",help="Allow missing snapshots, never count them as passes")
    parser.add_argument("--synthetic",action="store_true",help="Report separate synthetic controls")
    parser.add_argument("--analyzer",choices=["regex","hybrid","ast"],default="hybrid")
    sys.exit(run(parser.parse_args()))
