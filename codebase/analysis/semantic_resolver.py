"""Extract typed facts and classify request objects using the call receiver."""
import re
from .parser import text, field, walk
from .data_flow import reaching_writes

PROPERTY = re.compile(r"""^\$?(\w+)(?:(?:\.|->)(\w+)|\[['"](\w+)['"]\])$""")
BODY = {"content", "body", "payload", "data", "json", "entity", "form", "files"}
DEST = {"url", "uri", "endpoint", "requesturi"}
BASE = {"baseaddress", "baseurl", "base_url"}


def declaration(project, path, n, fn):
    name = text(field(n, "name"))
    typ = text(field(n, "type"))
    if n.type == "typed_parameter" and n.named_children:
        name = text(n.named_children[0])
    if n.type == "variable_declarator":
        typ = text(field(n.parent, "type"))
        if typ in ("var", "") and n.named_child_count > 1:
            typ = text(field(n.named_children[-1], "type"))
    if name and typ:
        project.relations.declare(path, fn, name, typ)


def assignment(project, path, n, fn, pair):
    rel = project.relations
    if pair:
        name, rhs = pair
        if fn is None or fn.type in ("constructor_declaration", "constructor_definition") and n.type == "assignment_expression":
            rel.constants[path, name].append((n, rhs))
        return
    left = field(n, "left") or field(n, "name")
    value = field(n, "right") or field(n, "value")
    if n.type == "assignment" and n.named_child_count == 2 and not left:
        left, value = n.named_children
    if not left or not value:
        return
    match = PROPERTY.fullmatch(text(left))
    if not match:
        return
    base, key = match[1], match[2] or match[3]
    if key.lower() in BASE:
        project.config.bases[path, base].append((fn, value))
    if base in ("this", "self") and fn and fn.type == "constructor_declaration":
        rel.constants[path, key].append((n, value))
    rel.write(path, fn, base, key, n, value)


def mutation(project, path, fn, node, callee, args):
    if not args:
        return
    parts = re.split(r"\.|->", callee)
    obj, method = parts[0].lstrip("$"), parts[-1].lower()
    if not obj.isidentifier():
        return
    put = project.relations.write
    if method in ("copyto", "copytoasync") and text(args[0]).isidentifier():
        receiver = field(field(node, "function"), "expression") or field(node, "object")
        if receiver:
            put(path, fn, text(args[0]), "stream", node, receiver, True)
    if method in ("add", "append", "attach", "put", "set") and len(parts) >= 2:
        key = text(args[0]).strip("\"'")
        if method in ("set", "put", "append") and len(args) > 1 and key.isidentifier():
            put(path, fn, obj, key, node, args[1], method == "append")
        else:
            put(path, fn, obj, parts[-2], node, args[0], True)
    if method.startswith("set") and method[3:] in BODY | DEST:
        put(path, fn, obj, method[3:], node, args[0])
    if method in ("connect", "connectasync"):
        project.connections[path, fn, obj].append((node, args[0]))


def receiver(node, invocation):
    callee, _ = invocation(node)
    parts = re.split(r"\.|->|::", callee)
    return parts[-2].lstrip("$") if len(parts) > 1 else ""


def request(project, path, fn, node, url, payload, invocation, unpack):
    """HTTP, SMTP, or local dispatch. A method named send is insufficient."""
    recv = receiver(node, invocation)
    typ = project.relations.type_of(path, fn, recv)
    if not recv:
        return
    if re.search(r"(?i)smtp", typ or recv):
        connections = project.connections[path, fn, recv]
        host = connections[0][1] if len(connections) == 1 and connections[0][0].end_byte <= node.start_byte else None
        return "SMTP", host, [url], [], set()
    name = text(url).lstrip("$")
    defs = project.local(path, fn, name, node.start_byte) if name.isidentifier() else []
    ctor = defs[0][1] if len(defs) == 1 else url
    verb, steps, gaps = "SEND", [], set()
    shape = text(ctor)
    known = re.search(r"(?i)HttpRequestMessage|HttpRequest\.newBuilder|http\.NewRequest|(?:requests\.)?Request\(", shape)
    if typ and not known and not re.search("http|requests|session", typ, re.I):
        return
    if not known and not re.search("http|requests|session", typ or recv, re.I) and recv != "client" and not payload:
        return
    if len(defs) > 1:
        return verb, None, [], [], {"ambiguous_request"}
    if defs:
        steps.append(defs[0][0])
    if "HttpRequestMessage" in shape:
        from .languages.csharp import send_request
        verb, url, payload = send_request(ctor)
        url = unpack(url)
        args = field(ctor, "arguments")
        if args and args.named_child_count:
            verb = text(args.named_children[0]).split(".")[-1].upper()
    elif "HttpRequest.newBuilder" in shape:
        url, payload = None, []
        for item in walk(ctor):
            if item.type != "method_invocation":
                continue
            target, values = invocation(item)
            key = target.split(".")[-1]
            if key in ("uri", "newBuilder") and values:
                url = values[0]
            if key in ("POST", "PUT") and values:
                verb, payload = key, values[:1]
    elif known:
        _, args = invocation(ctor)
        if len(args) >= 2:
            url, payload = args[1], args[2:3]
    elif not payload:
        url = None
    if name.isidentifier():
        writes, uncertain = reaching_writes(project.relations, path, fn, name,
                                             ctor.end_byte if defs else 0, node.start_byte)
        for write in writes:
            key = write.member.lower()
            if key in DEST:
                url = write.value
            elif key in BODY:
                payload = [write.value]
            else:
                continue
            steps.append(write.statement)
        if uncertain:
            gaps.add("conditional_write")
    return verb, url, payload, steps, gaps
