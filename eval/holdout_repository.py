"""Frozen, module-scoped C1 holdout. No analysis or network during --check."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

import repository as repo
import run_eval

LOCK = "09f249cefa5688ab8d3d16ad29132ea2864590db5cdfc0a72c5b6408d37bfd00"
MANIFEST = Path(__file__).with_name("holdout-repository-v7.json")
HOME = repo.LOCAL / "holdout-v7"
RESULT = HOME / "result.json"


def digest(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def prepare():
    raw = MANIFEST.read_text(encoding="utf8")
    if digest(raw) != LOCK:
        raise ValueError("Nhãn hoặc danh sách nguồn đã đổi.")
    rows = json.loads(raw)
    counts = Counter(r["domain"] for r in rows)
    if len(counts) != 6 or set(counts.values()) != {5} or len({r["sha256"] for r in rows}) != 30:
        raise ValueError("Bộ kiểm tra cần 6 nguồn, mỗi nguồn 5 tệp khác nhau.")
    paths = json.loads((HOME / "mapping.json").read_text(encoding="utf8"))
    dev_slugs, dev_files = set(), set()
    for key in {repo.repo(case) for case in repo.corpus()}:
        meta = json.loads((repo.LOCAL / (key + ".json")).read_text(encoding="utf8"))
        dev_slugs.add(meta["slug"].lower())
        dev_files.update(digest(v) for v in repo.archive(key)[1].values())
    sources, slugs = {}, set()
    for domain in counts:
        slug = json.loads((HOME / (domain + ".json")).read_text(encoding="utf8"))["slug"].lower()
        if slug in dev_slugs or slug in slugs:
            raise ValueError("Repository trùng.")
        slugs.add(slug)
        group = [r for r in rows if r["domain"] == domain]
        sha, files = repo.archive(domain, directory=HOME, selected={paths[r["id"]] for r in group})
        for row in group:
            source = files[paths[row["id"]]]
            if sha != row["archive"] or digest(source) != row["sha256"] or digest(source) in dev_files:
                raise ValueError("Nguồn không khớp hoặc trùng bộ phát triển.")
            sources[row["id"]] = {"module" + Path(paths[row["id"]]).suffix: source}
    return rows, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group(required=True)
    opts.add_argument("--check", action="store_true")
    opts.add_argument("--mode", choices=["hybrid", "rule"])
    args = parser.parse_args()
    if RESULT.exists() and not args.check:
        parser.error("Đã chấm holdout. Không ghi đè.")
    rows, sources = prepare()
    if args.check:
        print("30 mô-đun C1, 6 repository độc lập. Chỉ kiểm tra toàn vẹn, chưa chấm.")
        return
    import ai
    import tracing
    if args.mode == "hybrid" and (ai.MODEL_PROVIDER == "fake" or not ai.MODEL_NAME or not ai.API_KEY):
        parser.error("Thiếu cấu hình model thật.")
    scores = Counter()
    totals = Counter()
    def answer(files):
        # No case ID, expected state, task description or label justification enters the engine.
        ctx = repo.tools._context({}, files, [], entries=set(files))
        paths = repo.tools.verify_paths(ctx["sinks"], [], args.mode)
        import rules
        return rules.evaluate_c1(paths)["trang_thai"]
    for row in rows:
        run, _ = run_eval.call_case(answer, tracing, "holdout", sources[row["id"]])
        if run["error"]:
            raise RuntimeError("Lỗi khi chấm. Không xuất điểm dở dang.")
        verdict = row["expected"]
        scores[verdict] += int(run["output"] == verdict)
        totals[verdict] += 1
    version = hashlib.sha256()
    for path in sorted((repo.ROOT / "codebase").rglob("*.py")):
        version.update(path.read_bytes())
    result = dict(total=len(rows), correct=sum(scores.values()), correct_by_state=dict(scores),
                  totals=dict(totals), mode=args.mode, manifest=LOCK, engine=version.hexdigest())
    with RESULT.open("x", encoding="utf8") as stream:
        json.dump(result, stream, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
