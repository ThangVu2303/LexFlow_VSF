"""ASP.NET Core route attributes, EF entities and HttpRequestMessage."""
import re
from ..parser import field, text, walk


def send_request(request):
    # SendAsync(new HttpRequestMessage(HttpMethod.Post, url) { Content = ... })
    node = request.named_children[0] if request.type == "argument" and request.named_children else request
    args = field(node, "arguments")
    if node.type == "object_creation_expression" and args and len(args.named_children) >= 2:
        contents = [field(n, "right") for n in walk(node) if n.type == "assignment_expression"
                    and text(field(n, "left")) == "Content"]
        return "SEND", args.named_children[1], contents
    return "SEND", request, []


def route(fn):
    if not fn:
        return
    attrs = " ".join(text(n) for n in fn.named_children if n.type == "attribute_list")
    method = re.search(r'\bHttp(Post|Put|Patch|Get)\b(?:\(\s*"([^"]*)"\s*\))?', attrs)
    if not method:
        return
    suffix = method[2] or ""
    parent = fn.parent
    while parent and parent.type != "class_declaration":
        parent = parent.parent
    if not parent:
        return
    prefix = " ".join(text(n) for n in parent.named_children if n.type == "attribute_list")
    base = re.search(r'\bRoute\("([^"]+)"\)', prefix)
    if not base and not suffix:
        return
    name = text(field(parent, "name")).removesuffix("Controller")
    root = base[1].replace("[controller]", name) if base and not suffix.startswith("/") else ""
    return method[1].upper(), "/" + "/".join(x.strip("/") for x in (root, suffix) if x)


def entities(root):
    """Only project public scalar properties of declared EF entities."""
    result = {}
    for node in walk(root):
        if node.type != "class_declaration":
            continue
        name = text(field(node, "name"))
        body = field(node, "body")
        if not body:
            continue
        props = []
        for child in body.named_children:
            if child.type != "property_declaration":
                continue
            typ = text(field(child, "type")).rstrip("?")
            if not re.fullmatch(r"string|int|long|DateTime|Guid|bool|decimal|double|float|DateOnly", typ):
                continue
            if not re.search(r"\bpublic\b", text(child)) or "NotMapped" in text(child):
                continue
            props.append((text(field(child, "name")), child.start_point.row + 1))
        result[name] = props
    return result
