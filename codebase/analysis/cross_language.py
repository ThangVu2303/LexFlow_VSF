"""Join only literal method + path + field mappings to a unique handler."""
import re
from collections import defaultdict
from .parser import field, text, walk, parse, args
from .languages import csharp
from .code_index import CodeIndex


def route(lang, fn):
    if lang == "csharp":
        return csharp.route(fn)
    if not fn:
        return None
    if lang == "python" and fn.parent and fn.parent.type == "decorated_definition":
        header = " ".join(text(x) for x in fn.parent.named_children if x.type == "decorator")
        match = re.search(r"""\.(post|put|patch|get|route)\(\s*['"](/[^'"]+)['"]""", header)
        if match:
            verb = match[1].upper()
            if verb == "ROUTE":
                verbs = re.search(r"""methods\s*=\s*\[\s*['"]([A-Z]+)['"]\s*\]""", header)
                verb = verbs[1] if verbs else "GET"
            return verb, match[2]
    if lang == "java":
        attrs = " ".join(text(x) for x in fn.named_children if x.type == "modifiers")
        match = re.search(r'@(Post|Get|Put|Patch)Mapping\(\s*"(/[^"]+)"\s*\)', attrs)
        if match:
            return match[1].upper(), match[2]


def frontend(files):
    for path, code in files.items():
        if not re.search(r"\b(fetch|axios)\b", code):
            continue
        tree = parse(path, code)
        if not tree:
            continue
        idx = CodeIndex(path, code)
        for node in walk(tree.root_node):
            if node.type != "call_expression" or node.has_error:
                continue
            callee = text(field(node, "function"))
            values = args(node)
            if len(values) < 2 or values[0].type != "string":
                continue
            url = text(values[0])[1:-1].partition("?")[0]
            if not url.startswith("/") or url.startswith("//"):
                continue
            payload = values[1]
            if callee == "fetch":
                opts = {text(field(p, "key")).strip("'\""): field(p, "value") for p in payload.named_children if p.type == "pair"}
                verb = text(opts.get("method")).strip("'\"").upper()
                payload = opts.get("body")
                if payload and text(field(payload, "function")) == "JSON.stringify" and args(payload):
                    payload = args(payload)[0]
            elif callee in ("axios.post", "axios.put", "axios.patch"):
                verb = callee.split(".")[-1].upper()
            else:
                continue
            if not payload or payload.type != "object" or not verb:
                continue
            pairs = {}
            for pair in payload.named_children:
                if pair.type != "pair":
                    pairs.clear()
                    break
                key = text(field(pair, "key")).strip("'\"").lower()
                value = text(field(pair, "value"))
                if key in pairs:
                    pairs.clear()
                    break
                if re.fullmatch(r"[\w$]+(?:\.[\w$]+)+", value):
                    pairs[key] = value.split(".")[-1]
            if pairs:
                yield (verb, url), pairs, idx.at(node, "request")


def service_request(verb, url, payload, step):
    """Literal same-service requests from a Python dict or a C# anonymous object."""
    if not url.startswith("/") or url.startswith("//") or len(payload) != 1:
        return
    body = payload[0]
    if body.type == "keyword_argument":
        body = field(body, "value")
    if not body:
        return
    fields = {}
    if body.type == "dictionary":
        for pair in body.named_children:
            if pair.type != "pair" or field(pair, "key").type != "string":
                return
            key = text(field(pair, "key"))[1:-1].lower()
            value = text(field(pair, "value"))
            if key in fields or not re.fullmatch(r"\w+(?:\.\w+)+", value):
                return
            fields[key] = value.split(".")[-1]
    elif body.type == "anonymous_object_creation_expression":
        content = text(body).partition("{")[2].rpartition("}")[0]
        for item in content.split(","):
            match = re.fullmatch(r"\s*(?:(\w+)\s*=\s*)?(?:\w+\.)+(\w+)\s*", item)
            if not match or (match[1] or match[2]).lower() in fields:
                return
            fields[(match[1] or match[2]).lower()] = match[2]
    if fields:
        return (verb, url.partition("?")[0]), fields, step


def link(files, handlers, pending, internal):
    requests = defaultdict(list)
    if handlers:
        for key, fields, step in frontend(files):
            requests[key].append((fields, step))
        for key, fields, step in internal:
            requests[key].append((fields, step))
    for key, flow, accessed in pending:
        if not key or len(handlers[key]) != 1 or len(requests[key]) != 1:
            continue
        values, evidence = requests[key][0]
        if len(evidence.text) >= 500 or "[REDACTED]" in evidence.text:
            continue
        linked = {values[k.lower()] for k in accessed if k.lower() in values}
        if linked:
            flow.steps.insert(0, evidence)
            flow.fields = sorted(set(flow.fields) | linked)
