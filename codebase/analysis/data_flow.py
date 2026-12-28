"""Bounded backward slices from actual JS calls, keeping call-site bindings local."""
import re
import scanner
from tracing import decision
from .parser import args, field, text
from .call_graph import CallGraph, owner
from .slicing import Slice


def url_pattern(index, node, env, depth=0):
    """Fold literals and known aliases only. Unknown path/query components stay opaque."""
    if not node or depth > 10:
        return "$"
    def fold(child):
        return url_pattern(index, child, env, depth + 1)[:2048]
    if node.type == "identifier":
        value, prop, param = index.lookup(node, text(node))
        if prop:
            return "$"
        if param and env.get(param[0]):
            inputs = args(env[param[0]])
            return fold(inputs[param[1]]) if len(inputs) > param[1] else "$"
        return fold(value)
    if node.type == "string":
        return text(node)[1:-1]
    if node.type == "template_string":
        return "".join(text(c) if c.type == "string_fragment" else
                       fold(c.named_children[0]) if c.type == "template_substitution" and c.named_children
                       else "$" for c in node.named_children)
    if node.type == "binary_expression" and text(field(node, "operator")) == "+":
        return fold(field(node, "left")) + fold(field(node, "right"))
    if node.type in ("as_expression", "parenthesized_expression") and node.named_children:
        return fold(node.named_children[0])
    if node.type == "new_expression" and text(field(node, "constructor")) == "URL":
        values = args(node)
        if values:
            part = fold(values[0])
            if part.startswith("/") and not part.startswith("//") and len(values) > 1:
                return fold(values[1]).rstrip("/") + part
            return part
    return "$"


def endpoint(index, call, env):
    callee = text(field(call, "function"))
    inputs = args(call)
    if not inputs:
        return
    if re.fullmatch(r"(?:globalThis\.|window\.)?fetch|(?:axios|ky|got)(?:\.(?:post|get|put|patch|delete))?", callee):
        return scanner.http_endpoint(url_pattern(index, inputs[0], env))
    for regex, kind in ((scanner._AI_CALL, "ai_nuoc_ngoai"), (scanner._EMAIL, "email"),
                        (scanner._ANALYTICS, "analytics")):
        match = regex.search(callee + "(")
        if match:
            return kind, match[1].rstrip("(")


def analyze(index, files, entries=None):
    lines = {k: v.split("\n") for k, v in files.items() if k in index.trees}
    graph = CallGraph(index, entries)
    for serial, call in enumerate(index.calls, 1):
        if call.has_error:
            continue
        # Avoid enumerating paths for non-network operations.
        callee = text(field(call, "function"))
        if not (re.match(r"^(?:(?:globalThis|window)\.)?fetch$|^(axios|ky|got)\b", callee)
                or endpoint(index, call, {})):
            continue
        path = index.path(call)
        i = call.start_point.row
        seen = set()
        routes = graph.routes(call)
        if not routes and endpoint(index, call, {}):
            decision(sink_id="excluded_%03d" % serial, selected=False, method="skipped", reason="unreachable")
        for env, truncated in routes:
            dest = endpoint(index, call, env)
            if not dest:
                continue
            analysis = Slice(index, graph)
            if truncated:
                analysis.flags.add("limit")
            for arg in args(call):
                try:
                    analysis.trace(arg, env)
                except RecursionError:
                    analysis.flags.add("limit")
                    break
            role = graph.role(call, env, dest[1])
            signature = (dest, role, frozenset(analysis.payload_interpolated),
                         tuple(sorted(tuple(sorted(f)) for f, _ in analysis.payload_proofs)), tuple((r["file"], r["line"], r["column_byte"], r["operation"])
                                     for r in analysis.steps), frozenset(analysis.flags),
                         frozenset(analysis.fields), frozenset(analysis.recipient_fields))
            if signature in seen:
                continue
            seen.add(signature)
            sink = dict(file=path, line=i + 1, kind=dest[0], endpoint=dest[1], dong_lien_quan=[])
            # Keep adjacent statements and other invocations out of the verifier prompt.
            raw = scanner.redact(text(call))
            sink["sources"] = [{"file": path, "line": i + offset + 1, "text": line.strip()[:600]}
                               for offset, line in enumerate(raw.splitlines()[:60]) if line.strip()]
            sink["snippet"] = "\n".join(row["text"] for row in sink["sources"])
            sink["tu_dong"], sink["den_dong"] = i + 1, call.end_point.row + 1
            if len(raw.splitlines()) > 60 or any(len(line.strip()) > 600 for line in raw.splitlines()):
                analysis.flags.add("limit")
            sink["distance"] = graph.distance.get(owner(call))
            sink["entry"] = path in graph.entries
            sink["flow_role"] = role
            proofs = set()
            if not truncated and "transformation" not in analysis.flags:
                for fields, branch_steps in analysis.payload_proofs:
                    proofs.update(fields)
                    for row in branch_steps:
                        if row not in analysis.steps:
                            analysis.steps.append(row)
            steps = list(reversed(analysis.steps))
            steps.append({"file": path, "line": i + 1, "column_byte": call.start_point.column + 1,
                          "operation": "send"})
            for loc in steps:
                source = analysis.excerpts.get(id(loc), lines[loc["file"]][loc["line"]-1])
                loc["text"] = scanner.redact(source.strip())[:400]
            via = [{"file": loc["file"], "line": loc["line"]} for loc in steps if loc["operation"] == "argument"]
            if via:
                sink["call_sites"] = via
            sink["ast"] = {"steps": steps, "fields": sorted(analysis.fields), "flags": sorted(analysis.flags)}
            sink["flow"] = "\n".join([loc["text"] for loc in steps[:-1]] + [sink["snippet"]])
            sink["ast"]["database_fields"] = sorted(analysis.db_fields | proofs)
            sink["ast"]["payload_interpolated"] = sorted(analysis.payload_interpolated)
            sink["ast"]["fields"] = sorted(analysis.fields | proofs)
            sink["ast"]["payload_fields"] = sorted(proofs)
            sink["ast"]["payload_flags"] = sorted(analysis.gaps)
            sink["ast"]["interpolated"] = sorted(analysis.interpolated)
            sink["ast"]["request_fields"] = sorted(analysis.request_fields)
            sink["ast"]["recipient_fields"] = sorted(analysis.recipient_fields)
            yield sink
