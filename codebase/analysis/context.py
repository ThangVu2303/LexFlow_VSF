"""Merge complete AST calls with incomplete excerpts, without duplicating calls."""
import re
import scanner
from . import mode, limit, enabled


def build(files, case, fragments, columns, entries=None, coverage=None):
    from . import ai_extractor, generic_parser
    from .coverage import report
    from .ir import native_flow
    from .language_detector import detect, CONFIG, NATIVE

    selected = mode()
    all_files = files
    languages = {p: detect(p, src) for p, src in all_files.items()}
    methods, files, candidates = {}, {}, []
    project = generic_parser.Project(all_files, languages)
    remaining = limit("GENERIC_AST_MAX_MB", 32, 256) * 1024 * 1024
    for path, lang in languages.items():
        source = all_files[path]
        if lang in NATIVE or (fragments and path == "input"):
            files[path] = source
            continue
        if lang in CONFIG:
            methods[path] = "schema" if lang == "sql" else "config"
            continue
        before = len(project.outgoing)
        size = len(source.encode("utf8"))
        if lang == "unknown" or selected == "regex":
            method = "unsupported"
        elif size > remaining:
            method = "budget"
        else:
            remaining -= size
            method = project.add(path, source, lang)
        if method != "budget" and before == len(project.outgoing) and len(candidates) < 12 and (
                method == "unsupported" or lang in {"cobol", "apex", "abap", "fortran"}):
            found = list(ai_extractor.candidates(path, lang, source))
            if found:
                method = "candidate"
                candidates.extend(found[:12-len(candidates)])
        methods[path] = method
    seen_columns = {(c["table"], c["column"]) for c in columns}
    for col in project.columns():
        if (col["table"], col["column"]) not in seen_columns:
            columns.append(col)
    from .file_inventory import test_file
    consent = scanner.find_consent({p: src for p, src in all_files.items()
                                    if (languages[p] not in CONFIG or languages[p] == "sql") and not test_file(p)},
                                   [col for col in columns if not test_file(col.get("file") or "")])
    complete = set()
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
        if not fragments:
            from .consent_analyzer import registration_review
            registration_review(index, all_files, consent)
        # Reuse native trees for member writes without replacing V10 call-site bindings.
        for path in sorted(complete):
            if "process.env." in files[path] or "import.meta.env." in files[path] or re.search(r"""(?:\.\w+|\[['"]\w+['"]\])\s*=(?!=)|\.(?:set|append)\(""", files[path]):
                project.add(path, files[path], languages[path], tree=index.trees[path])
    if fragments and selected != "ast":
        scanner.case_context(files, sinks, case.get("mo_ta"))
    scanner.link_requests(files, sinks)
    for path in files:
        methods[path] = "native" if path in complete else "regex" if selected != "ast" else "error"
    for sink in sinks:
        enrich(sink, files)
        sink["ir"] = native_flow(sink, languages.get(sink["file"], "unknown"))
    by_span = {(s["file"], s.get("call_span")): s for s in sinks if s.get("call_span")}
    for extra in project.flows(files, methods):
        if extra["file"] not in files:
            sinks.append(extra)
            continue
        steps = extra["ast"]["steps"]
        last = steps[-1]
        native = by_span.get((extra["file"], (last["start_byte"], last["end_byte"])))
        if not native and "runtime_config" in extra["ir"]["gaps"] and not entries:
            sinks.append(extra)
            continue
        if (not native or not any(r["operation"] == "property_write" for r in steps)
                or native.get("endpoint") != extra["endpoint"] or native.get("via")):
            continue
        ast = native["ast"]
        if ast["flags"]:
            continue
        # Replace just the slice. Never infer a proven source from an unresolved branch.
        native.update(ast=extra["ast"], ir=extra["ir"], generic=True,
                      sources=extra["sources"], fragments=extra["fragments"], flow=extra["flow"])
    sinks.extend(candidates)
    from .consent_analyzer import assess
    assess(consent, {k:v for k,v in all_files.items() if languages[k] not in CONFIG},
           columns, sinks, repository=not fragments)
    if coverage is not None:
        coverage.update(report(all_files, languages, methods))
        consent["incomplete_scan"] = any(
            coverage["skipped"].get(k) for k in ("large", "unreadable", "budget")
        ) or any(status in ("budget", "error", "regex", "unsupported") and
                 re.search(r"auth|consent|signup|register|privacy|policy", path, re.I)
                 for path, status in methods.items())
    return sinks, consent


# Fixed categories can be recorded in a trace without user identifiers.
_STAGES = {
    "source": {"identity_document", "request", "property", "source", "database", "projection", "session_subject", "form_input",
               "service_identity", "subject_location", "parameter_source"},
    "binding": {"implementation", "iteration", "resolved_key", "unresolved_key", "argument", "binding", "parameter_definition", "callback_input", "return_value"},
    "transformation": {"transformation", "join", "map", "flatMap", "concat", "stringify", "interpolation",
                       "replace", "replaceAll", "toString", "slice", "map_callback", "template",
                       "trim", "split", "substring", "branch", "toLowerCase", "toUpperCase"},
    "payload": {"request_setup", "property_write", "assignment", "outbound_field", "message_part", "payload"},
    "sink": {"send"},
}
_STAGE = {op: key for key, ops in _STAGES.items() for op in ops}


def span(row):
    return row["file"], row.get("start_byte"), row.get("end_byte")


def inside_call(sink, row):
    if row["operation"] == "send":
        return True
    if row["file"] != sink["file"] or "call_span" not in sink:
        return False
    start, end = sink["call_span"]
    return ("node_start" in row and "node_end" in row
            and start <= row["node_start"] and row["node_end"] <= end)


def audit(sink):
    """Map each traced stage to the code that is actually available to the verifier."""
    refs = {span(f): (i, f) for i, f in enumerate(sink.get("fragments", []), 1)}
    stages, missing = {}, set()
    for row in sink.get("ast", {}).get("steps", []):
        stage = _STAGE.get(row["operation"])
        if not stage:
            continue
        if inside_call(sink, row):
            if sink.get("call_clipped"):
                missing.add(stage)
            ref = "S"
        else:
            match = refs.get(span(row))
            if not match or match[1].get("clipped") or not match[1]["text"].strip():
                missing.add(stage)
                continue
            ref = "F%d" % match[0]
        link = ref + "/" + row["operation"]
        links = stages.setdefault(stage, [])
        if link not in links:
            links.append(link)
    return {k: stages[k] for k in _STAGES if k in stages}, sorted(missing)


def omitted_spans(sink):
    """Dropped excerpts can be recovered on a second pass. Clipped ones need review."""
    visible = {span(row) for row in sink.get("fragments", [])}
    return {span(row) for row in sink.get("ast", {}).get("steps", [])
            if row["operation"] in _STAGE and not inside_call(sink, row)} - visible


def enrich(sink, files):
    cap = limit("EVIDENCE_MAX_FRAGMENTS", 12, 32)
    ast = sink.get("ast", {})
    if ast:
        # Keep separate statements on the same line, including wrapper signatures.
        # Reserve space for the bindings before adding optional context.
        priority = {"assignment": 0, "binding": 0, "parameter_definition": 0,
                    "argument": 1, "database": 1, "projection": 1, "form_input": 1,
                    "return_value": 1, "message_part": 1, "session_subject": 1, "service_identity": 1}
        candidates = {}
        for row in sorted(ast["steps"], key=lambda x: priority.get(
                x["operation"], 2 if x["operation"] in _STAGE else 3)):
            if not inside_call(sink, row) and row["text"]:
                candidates.setdefault(span(row), row)
        fragments = list(candidates.values())
        sink["fragments"] = fragments[:cap]
        if enabled("CONTEXT_EXPANSION_ENABLED") and enabled("AI_SECOND_PASS_ENABLED"):
            sink["expansion"] = fragments[cap:3 * cap]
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
