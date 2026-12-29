"""Small adapters for language-specific calls and request/response APIs."""
import re
from . import csharp

METHODS = {
    "post": "POST", "postasync": "POST", "postasjsonasync": "POST",
    "postforobject": "POST", "postforentity": "POST", "httppost": "POST",
    "put": "PUT", "putasync": "PUT", "putasjsonasync": "PUT", "patch": "PATCH",
    "get": "GET", "getasync": "GET", "getfromjsonasync": "GET",
    "sendasync": "SEND", "request": "REQUEST", "http_post": "POST",
}


def outbound(lang, callee, args):
    """Return method, URL expression and payload nodes. Never treat URL literals as calls."""
    if lang in ("javascript", "typescript", "tsx") and callee == "fetch" and len(args) >= 2:
        fields = {p.child_by_field_name("key").text.strip(b"'\""): p.child_by_field_name("value")
                  for p in args[1].named_children if p.type == "pair"}
        if fields.get(b"body"):
            return "POST", args[0], [fields[b"body"]]
    if "HttpRequest.newBuilder" in callee and callee.endswith((".POST", ".GET", ".PUT", ".DELETE")):
        return None
    if lang == "python" and callee.endswith((".Request", ".PreparedRequest")):
        return None
    if lang == "python" and args and callee in ("urllib.request.urlopen", "urlopen", "opener.open"):
        return "OPEN", args[0], args[1:2]
    name = re.split(r"->|::|\.", callee)[-1].lower()
    if name in ("send", "do") and re.search(r"(?:client|http|smtp|session|mailer|transport|requests)", callee, re.I):
        return "SEND", args[0], []
    method = METHODS.get(name)
    if not method or not args:
        return None

    if name == "get" and not re.search(r"http|requests|client|aiohttp|resttemplate", callee, re.I):
        return None
    if name == "get" and not re.match(rb"""(?:['"]https?://|[a-zA-Z_]\w*$)""", args[0].text):
        return None
    if name in ("post", "put", "request", "patch") and not re.search(
            r"http|requests|client|rest|axios|urllib|session|guzzle|faraday|reqwest|webhook|api", callee, re.I):
        return None
    if method == "REQUEST" and len(args) >= 2 and args[0].text.strip(b"'\"").upper() in (
            b"GET", b"POST", b"PUT", b"PATCH", b"DELETE"):
        method, args = args[0].text.decode().strip("'\"").upper(), args[1:]
    if method == "GET":
        params = [a for a in args[1:] if a.type == "keyword_argument"
                  and a.child_by_field_name("name").text == b"params"]
        return method, args[0], params
    payload = args[1:2]
    if lang == "go" and len(args) == 3:
        payload = args[2:]
    if lang == "python":
        payload = [a for a in args[1:] if a.type == "keyword_argument" and
                   a.child_by_field_name("name").text in (b"data", b"json", b"files", b"content", b"params")]
        if len(args) > 1 and args[1].type != "keyword_argument":
            payload.append(args[1])
    return method, args[0], payload
