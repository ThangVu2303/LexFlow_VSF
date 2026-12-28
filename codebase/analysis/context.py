"""Merge complete AST calls with incomplete excerpts, without duplicating calls."""
import re
import scanner
from . import mode, limit, enabled


def build(files, case, fragments, columns, entries=None):
    selected = mode()
    consent = scanner.find_consent(files, columns)
    if selected == "regex":
        sinks = scanner.find_sinks(files)
    else:
        from .symbols import Index
        from .data_flow import analyze
        index = Index(files)
        complete = {path for path, tree in index.trees.items() if not tree.root_node.has_error}
        sinks = list(analyze(index, files, entries))
        if selected == "hybrid":
            used = {(s["file"], s["line"]) for s in sinks}
            for s in scanner.find_sinks(files, skip_paths=complete):
                root = s.get("via", [s])[-1]
                if root["file"] not in complete and (s["file"], s["line"]) not in used:
                    s["fallback"] = "incomplete_or_unsupported"
                    sinks.append(s)
        resolve_consent(index, consent)
    if fragments and selected != "ast":
        scanner.case_context(files, sinks, case.get("mo_ta"))
    scanner.link_requests(files, sinks)
    for sink in sinks:
        enrich(sink, files)
    return sinks, consent


def enrich(sink, files):
    cap = limit("EVIDENCE_MAX_FRAGMENTS", 12, 32)
    ast = sink.get("ast", {})
    if ast:
        # Avoid attaching unrelated sparse excerpts to a complete syntax tree.
        sink["fragments"] = []
        seen = {(s["file"], s["line"], s["text"]) for s in sink["sources"]}
        source_rows = {(s["file"], s["line"]) for s in sink["sources"]}
        priority = {"database": 0, "projection": 0, "argument": 0, "interpolation": 1, "binding": 2, "outbound_field": 2, "property": 3,
                    "template": 4, "map_callback": 5, "source": 6, "assignment": 7}
        priority.update({"iteration": 4, "branch": 5, "resolved_key": 5})
        ordered = sorted(ast["steps"], key=lambda r: priority.get(r["operation"], 8))
        for row in ordered:
            if row["operation"] == "send" or (row["file"], row["line"]) in source_rows:
                continue
            key = (row["file"], row["line"], row["text"])
            if key not in seen:
                sink["fragments"].append(row)
                seen.add(key)
        if enabled("CONTEXT_EXPANSION_ENABLED") and enabled("AI_SECOND_PASS_ENABLED"):
            # Keep the next round within this invocation. Prefer missing bindings and database reads.
            sink["expansion"] = sink["fragments"][cap:3 * cap]
        sink["fragments"] = sink["fragments"][:cap]
        return
    sink["fragments"] = sink.get("fragments", [])[:cap]
    if not enabled("CONTEXT_EXPANSION_ENABLED") or not enabled("AI_SECOND_PASS_ENABLED"):
        return
    # Additional context is only eligible for a second pass if not in the first prompt.
    known = {(s["file"], s["line"]) for s in sink["sources"] + sink["fragments"]}
    want = scanner._idents(sink["flow"])
    for fragment in sink["fragments"]:
        want.update(scanner._idents(fragment["text"]))
    extra = []
    for path in sorted({p for p, _ in known}):
        if path not in files:
            continue
        for i, line in enumerate(files[path].split("\n"), 1):
            if (path, i) in known or not line.strip() or line.strip().startswith(("//", "*")):
                continue
            definition = re.search(r"\b(?:function|const|let|var)\s+([\w$]+)", line)
            if definition and definition[1] in want:
                extra.append({"file": scanner.redact(path), "line": i, "text": scanner.redact(line.strip())[:400]})
            if len(extra) >= cap:
                break
        if len(extra) >= cap:
            break
    if extra:
        sink["expansion"] = extra


def resolve_consent(index, consent):
    """Recognize a direct local alias of a subject in a consent write and its later use."""
    from .parser import field, text
    from .symbols import ancestor, FUNCTIONS
    table = consent.get("bang_consent")
    if not table or not consent.get("thieu_pham_vi"):
        return

    def properties(obj):
        return {text(field(p, "key")).strip("'\""): field(p, "value")
                for p in obj.named_children if p.type == "pair"}

    def subject(props):
        node = next((props[k] for k in ("user_id", "customer_id", "subject_id", "phone", "email", "sdt", "userId")
                     if k in props), None)
        if not node:
            return None
        suffix = ""
        for _ in range(6):
            if node.type == "member_expression":
                suffix = "." + text(field(node, "property")) + suffix
                node = field(node, "object")
            if not node or node.type != "identifier":
                return None
            val, prop, param = index.lookup(node, text(node))
            if prop:
                return None
            if not val:
                return (param or text(node), suffix)
            node = val

    def purpose(props):
        n = props.get("purpose") or props.get("muc_dich") or props.get("mucDich")
        return text(n) if n and n.type == "string" else None

    writes, covered = set(), set()
    for obj in index.objects:
        path = index.path(obj)
        if index.trees[path].root_node.has_error:
            continue
        fields = properties(obj)
        actor, goal = subject(fields), purpose(fields)
        if not actor or not goal:
            continue
        key = path, ancestor(obj, FUNCTIONS | {"statement_block"}), actor, goal
        parent = obj.parent.parent if obj.parent and obj.parent.type == "arguments" else None
        fn = text(field(parent, "function"))
        if re.search(r"""\.from\(\s*['"]""" + re.escape(table) + r"""['"]\s*\)\.(insert|upsert)$""", fn):
            writes.add(key)
        elif key in writes:
            covered.add((path, obj.start_point.row + 1))
    consent["thieu_pham_vi"] = [gap for gap in consent["thieu_pham_vi"]
                                if (gap["file"], gap["line"]) not in covered]
