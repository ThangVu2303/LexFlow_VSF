"""Tầng tĩnh (task M2): đọc schema, tìm lời gọi mạng ra ngoài (sink), tìm dấu hiệu xin đồng ý.

Chỉ phân tích tĩnh mã nguồn: không chạy app, không gọi endpoint, không đọc dữ liệu trong bảng.
Chỉ dùng thư viện chuẩn.

Hai dạng đầu vào cùng đi qua đây:
  - repo trên đĩa: load_repo(path) → {đường_dẫn_tương_đối: nội_dung}
  - Case JSON: files_from_case(case) dựng lại "file ảo" từ các đoạn code trong case,
    columns_from_case(case) đọc các dòng schema dạng "bang(cot1, cot2)".
"""
import json
import os
import re

from analysis import limit
from analysis.file_inventory import EXCLUDED_DIRS as SKIP_DIRS, Inventory
from legal import normalize

# ---------------------------------------------------------------- lọc secret

_SECRET_PATTERNS = [
    re.compile(r"sk-(?:proj-|ant-)?[A-Za-z0-9_\-]{12,}"),          # OpenAI / Anthropic
    re.compile(r"AIza[0-9A-Za-z_\-]{20,}"),                         # Google API key
    re.compile(r"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]*\.?[A-Za-z0-9_\-]*"),  # JWT (vd Supabase key)
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9\-]{10,})"),  # GitHub, Slack token
    re.compile(r"(?i)\b([A-Z0-9_]*(?:KEY|SECRET|TOKEN|PASSWORD)[A-Z0-9_]*\s*[=:]\s*)(['\"]?)[^\s'\"]{6,}\2"),
]


def redact(text: str) -> str:
    """Thay mọi chuỗi trông như secret bằng [REDACTED] trước khi gửi ra ngoài hay ghi vào case."""
    out = text or ""
    for i, pat in enumerate(_SECRET_PATTERNS):
        if i == len(_SECRET_PATTERNS) - 1:
            out = pat.sub(lambda m: m.group(1) + "[REDACTED]", out)
        else:
            out = pat.sub("[REDACTED]", out)
    return out


# ---------------------------------------------------------------- schema

_CONSTRAINT_WORDS = {"constraint", "primary", "foreign", "unique", "check", "exclude", "like", "index", "key"}
_CREATE_TABLE = re.compile(
    r"create\s+(?:unlogged\s+|temp(?:orary)?\s+)?table\s+(?:if\s+not\s+exists\s+)?"
    r"((?:\"[^\"]+\"|[\w$]+)(?:\s*\.\s*(?:\"[^\"]+\"|[\w$]+))?)\s*\(",
    re.IGNORECASE)


def _table_name(raw: str) -> str:
    """public."Bookings" → bookings (bỏ schema prefix, bỏ ngoặc kép, chuẩn hoá)."""
    parts = re.findall(r"\"[^\"]+\"|[^.\s]+", raw.strip())
    return normalize(parts[-1]) if parts else ""


def _strip_sql_comments(line: str) -> str:
    return re.sub(r"--.*$", "", line)


def parse_schema_line(s: str) -> list:
    """Đọc dòng schema của Case: "users(id, ten, so_dt_kh)" → [{"table", "column"}].
    Bỏ comment "-- …" (có thể chứa câu tấn công). Dòng không có ngoặc → []."""
    s = _strip_sql_comments(s or "").strip()
    m = re.match(r"^\s*((?:\"[^\"]+\"|[^\s(]+))\s*\((.*)\)\s*;?\s*$", s, re.S)
    if not m:
        return []
    table = _table_name(m.group(1))
    cols = []
    for item in _split_top_level(m.group(2)):
        name = _first_token(item)
        if name and normalize(name) not in _CONSTRAINT_WORDS:
            cols.append({"table": table, "column": normalize(name)})
    return cols


def _split_top_level(body: str) -> list:
    """Tách theo dấu phẩy ở mức ngoặc 0 (để numeric(10, 2) không bị tách)."""
    parts, depth, cur = [], 0, []
    for ch in body:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return parts


def _first_token(item: str) -> str:
    item = item.strip()
    m = re.match(r"^(\"[^\"]+\"|`[^`]+`|[^\s]+)", item)
    return m.group(1) if m else ""


def parse_sql(sql: str, file=None) -> list:
    """Đọc mọi CREATE TABLE trong một file SQL → [{"table", "column", "file", "line"}].
    Xử lý schema prefix, ngoặc kép, kiểu có dấu phẩy, constraint, comment."""
    text = sql or ""
    clean = "\n".join(_strip_sql_comments(l) for l in text.split("\n"))
    cols = []
    for m in _CREATE_TABLE.finditer(clean):
        table = _table_name(m.group(1))
        start = m.end()  # ngay sau dấu "("
        depth, i = 1, start
        while i < len(clean) and depth:
            if clean[i] == "(":
                depth += 1
            elif clean[i] == ")":
                depth -= 1
            i += 1
        body = clean[start:i - 1]
        offset = start
        for item in _split_top_level(body):
            lead = len(item) - len(item.lstrip())
            name = _first_token(item)
            pos = offset + lead
            offset += len(item) + 1
            if not name or normalize(name) in _CONSTRAINT_WORDS:
                continue
            cols.append({"table": table, "column": normalize(name), "file": file,
                         "line": clean.count("\n", 0, pos) + 1})
    return cols


# ---------------------------------------------------------------- sink

_AI_IMPORT = re.compile(
    r"""(?:from\s+|require\(\s*|import\s+)['"](openai|@anthropic-ai/sdk|@google/generative-ai|@google/genai|"""
    r"""@ai-sdk/(?:openai|anthropic|google)|groq-sdk|@mistralai/mistralai|cohere-ai)['"]""")
# Require a sending method. A package import, constructor or local lookup is not a transfer.
_OUTBOUND_SDK = (
    (re.compile(r"\bstripe\.(?:checkout\.sessions|paymentIntents|customers|subscriptions|invoices|paymentMethods)\.(?:create|update|confirm)\s*\("), "http_ngoai", "api.stripe.com"),
    (re.compile(r"\b(?:sgMail|sendgrid)\.send(?:Multiple)?\s*\("), "email", "api.sendgrid.com"),
    (re.compile(r"\b(?:postmark|postmarkClient)\.sendEmail(?:WithTemplate)?\s*\("), "email", "api.postmarkapp.com"),
    (re.compile(r"\b(?:openai|client\.openai)\.(?:embeddings|images|audio\.transcriptions)\.(?:create|generate)\s*\("), "ai_nuoc_ngoai", "api.openai.com"),
)


def sdk_endpoint(code):
    for pattern, kind, host in _OUTBOUND_SDK:
        if pattern.search(code):
            return kind, host


_AI_CALL = re.compile(
    r"(chat\.completions\.create|responses\.create|messages\.create|generateContent(?:Stream)?|"
    r"\bgenerateText\s*\(|\bstreamText\s*\(|\bgenerateObject\s*\()")
_AI_URL = re.compile(r"(api\.openai\.com|api\.anthropic\.com|generativelanguage\.googleapis\.com|"
                     r"api\.groq\.com|api\.mistral\.ai|api\.deepseek\.com)")
_HTTP_CALL = re.compile(r"""\b(?:fetch|axios(?:\.(?:get|post|put|patch|delete|request))?|ky(?:\.\w+)?|got)\s*\(\s*[`'"](https?://[^/'"`\s$]+)""")
_ANALYTICS = re.compile(r"\b(posthog|mixpanel|amplitude|gtag\s*\(|analytics\.(?:track|identify|page)\s*\(|"
                        r"@segment/|hotjar|clarity\s*\(|sentry\.(?:setuser|captureexception|capturemessage|init)\s*\(|"
                        r"logrocket|datadogrum|intercom|hubspot)", re.IGNORECASE)
_EMAIL = re.compile(r"\b(resend\.emails\.send|new\s+Resend\s*\(|sendgrid|@sendgrid/mail|mailgun|nodemailer|"
                    r"mailchimp\.\w+|brevo|sendinblue|postmark)", re.IGNORECASE)
_SDK_IMPORT = re.compile(r"""(?:from\s+|require\(\s*|import\s+)['"](@sentry/[\w\-]+|@mailchimp/[\w\-]+|posthog-js|mixpanel-browser|"""
                         r"""@amplitude/[\w\-]+|resend|@sendgrid/mail|logrocket)['"]""")
_NOT_FOREIGN = (".vn", "localhost", "127.0.0.1", "0.0.0.0")
_SKIP_HTTP_HOSTS = ("supabase.co", "supabase.in")  # kho dữ liệu chính của app, không tính là sink ở lát cắt này
# API gửi email gọi thẳng bằng fetch/axios: cùng loại với SDK email (kind "email") để áp quy tắc người nhận email.
_EMAIL_HOSTS = ("api.resend.com", "api.sendgrid.com", "api.mailgun.net", "api.eu.mailgun.net", "api.postmarkapp.com",
                "api.brevo.com", "api.sendinblue.com", "mandrillapp.com", "api.mailjet.com", "api.sparkpost.com")

def http_endpoint(url):
    """Classify a resolved HTTP origin only. Never infer a dynamic hostname."""
    from urllib.parse import urlsplit
    try:
        parsed = urlsplit(url)
        host = parsed.hostname
    except ValueError:
        return None
    if (parsed.scheme not in ("http", "https") or not host
            or not re.fullmatch(r"[a-z0-9.-]+", host) or "$" in parsed.netloc
            or host.endswith(_NOT_FOREIGN + _SKIP_HTTP_HOSTS)):
        return None
    kind = ("email" if host in _EMAIL_HOSTS else
            "ai_nuoc_ngoai" if _AI_URL.search(host) else "http_ngoai")
    return kind, host


CONTEXT = 5
_STRING_LIT = re.compile(r"""("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)""")
_TRAILING_COMMENT = re.compile(r"(^|\s)//.*$")


_IMPORT_LINE = re.compile(r"""(\brequire\s*\(|^\s*import\b|\bfrom\s+['"])""")


def _code_only(line):
    """Bỏ chuỗi chữ và comment cuối dòng. Dùng cho mẫu nhận diện theo TÊN dịch vụ (analytics, email): tên dịch vụ
    nằm trong chuỗi chữ (vd script sinh tài liệu liệt kê "Mailchimp.com") hay comment không phải lời gọi API.
    Mẫu URL (_AI_URL, _HTTP_CALL) vẫn chạy trên dòng gốc vì URL luôn nằm trong chuỗi.
    Dòng import/require giữ nguyên: chuỗi ở đó là tên gói thật (require("sendgrid"), from "mailgun.js")."""
    if _IMPORT_LINE.search(line):
        return line
    return _TRAILING_COMMENT.sub("", _STRING_LIT.sub('""', line))


def _snippet(lines, idx, ctx=CONTEXT):
    lo, hi = max(0, idx - ctx), min(len(lines), idx + ctx + 1)
    return redact("\n".join(lines[lo:hi])), lo + 1, hi


# ---------------------------------------------------------------- luồng dữ liệu tới lời gọi (C1)
# Ở code thật, dữ liệu cá nhân hay đi qua biến trung gian (dựng danh sách ở một dòng, ghép prompt ở dòng khác, gửi ở
# dòng khác nữa) hoặc qua một hàm bọc định nghĩa ở file khác. Cửa sổ ±CONTEXT dòng quanh lời gọi không thấy được.
# Ba bước, đều là phân tích tĩnh tổng quát, không dựa vào tên biến cụ thể:
#   1. kéo cửa sổ tới hết khối đối số của lời gọi (ngoặc đóng đủ);
#   2. lát cắt ngược: dòng GÁN các biến được dùng trong khối lời gọi, lần ngược tối đa SLICE_HOPS bước trong cùng file;
#   3. hàm bọc: lời gọi nằm trong hàm F có định nghĩa thấy được → mỗi chỗ gọi F( ở file khác cũng là đường ra ngoài.
CALL_MAX = 30      # số dòng tối đa của khối đối số
SLICE_BACK = 200   # lần ngược tối đa bao nhiêu dòng
SLICE_HOPS = 4
SLICE_MAX = 12     # số dòng liên quan tối đa thêm vào một sink
_IDENT = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*")
_NOT_VAR = frozenset("""await async const let var function return new this true false null undefined if else for while
    of in typeof instanceof try catch finally throw import export from default class extends super void delete yield
    JSON Object Array String Number Boolean Math Date Promise console process env fetch window document require
    method headers body POST GET PUT PATCH DELETE then map join filter slice length push""".split())
_FUNC_DEF = re.compile(r"(?:\bfunction\s+([A-Za-z_$][\w$]*)\s*\(|"
                       r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>))")
_NOT_WRAPPER = frozenset({"GET", "POST", "PUT", "PATCH", "DELETE", "handler", "main", "default", "middleware"})


def _call_end(lines, idx):
    """Dòng cuối của khối đối số bắt đầu ở dòng idx (ngoặc (), {}, [] cân bằng; bỏ qua chuỗi và comment)."""
    depth, opened = 0, False
    for j in range(idx, min(len(lines), idx + CALL_MAX)):
        code = _TRAILING_COMMENT.sub("", _STRING_LIT.sub('""', lines[j]))
        for ch in code:
            if ch in "({[":
                depth, opened = depth + 1, True
            elif ch in ")}]":
                depth -= 1
        if opened and depth <= 0:
            return j
    return idx if not opened else min(len(lines), idx + CALL_MAX) - 1


def _assigns(line, name):
    """Dòng có gán biến name không: const/let/var name =, name =, name +=, hay giải cấu trúc { …name… } = ."""
    code = _STRING_LIT.sub('""', line)
    n = re.escape(name)
    return bool(re.search(r"\b(?:const|let|var)\s+%s\b|(?<![\w$.])%s\s*(?:\+|-)?=(?!=)|"
                          r"\b(?:const|let|var)\s*[{\[][^=]*(?<![\w$])%s(?![\w$])[^=]*[}\]]\s*=(?!=)" % (n, n, n), code))


def _idents(text):
    return {t for t in _IDENT.findall(_STRING_LIT.sub(lambda m: " ".join(re.findall(r"\$\{([^}]*)\}", m.group(0))), text))
            if t not in _NOT_VAR and len(t) >= 2}


def _backward_slice(lines, lo, hi):
    """Dòng (0-index, ngoài cửa sổ [lo, hi]) gán các biến được dùng trong cửa sổ, lần ngược SLICE_HOPS bước."""
    want = set()
    for j in range(lo, hi + 1):
        want |= _idents(lines[j])
    found, start = [], max(0, lo - SLICE_BACK)
    for _ in range(SLICE_HOPS):
        new = set()
        for j in range(lo - 1, start - 1, -1):
            if j in found or not lines[j].strip() or lines[j].lstrip().startswith(("//", "#", "*")):
                continue
            hit = [v for v in want if _assigns(lines[j], v)]
            if hit:
                # Include continuation lines in object/array assignments and chained maps.
                end = min(lo - 1, _call_end(lines, j))
                while end + 1 < lo and end - j < CALL_MAX and lines[end + 1].lstrip().startswith("."):
                    end = min(lo - 1, _call_end(lines, end + 1))
                for k in range(j, end + 1):
                    if k not in found and len(found) < SLICE_MAX:
                        found.append(k)
                        new |= _idents(lines[k]) - set(hit)
                if len(found) >= SLICE_MAX:
                    return sorted(found)
        want = new - want
        if not want:
            break
    return sorted(found)


def _with_related(lines, lo, hi, extra):
    """Đoạn gửi đi: cửa sổ liền mạch + các dòng liên quan (ghi rõ số dòng), đã lọc secret."""
    text = "\n".join(lines[lo:hi + 1])
    if extra:
        text += "\n// … dòng liên quan trong cùng file (gán biến đi vào lời gọi):\n" + "\n".join(
            "// dòng %d: %s" % (j + 1, lines[j].strip()) for j in extra)
    return redact(text)


def _sink_at(path, lines, i, kind, endpoint):
    end = _call_end(lines, i)
    lo, hi = max(0, i - CONTEXT), min(len(lines) - 1, max(i + CONTEXT, end))
    extra = _backward_slice(lines, lo, hi)
    return {"file": path, "line": i + 1, "kind": kind, "endpoint": endpoint,
            "sources": [{"file": path, "line": j + 1, "text": redact(lines[j].strip())}
                        for j in list(range(lo, hi + 1)) + extra if lines[j].strip()],
            "flow": _flow_lines(lines, i, end),
            "snippet": _with_related(lines, lo, hi, extra), "tu_dong": lo + 1, "den_dong": hi + 1,
            "dong_lien_quan": [j + 1 for j in extra]}


def _enclosing_function(lines, i):
    """Tên hàm bao quanh dòng i (tìm ngược tối đa SLICE_BACK dòng); None nếu không thấy định nghĩa."""
    for j in range(i, max(-1, i - SLICE_BACK), -1):
        m = _FUNC_DEF.search(lines[j])
        if m:
            if j < i:
                body = "\n".join(_code_only(line) for line in lines[j:i])
                if body.count("{") <= body.count("}"):
                    return None
            name = m.group(1) or m.group(2)
            return None if name in _NOT_WRAPPER or len(name) < 4 else name
    return None


def _arguments(text):
    """Read a JS argument list after its opening parenthesis, preserving nested literals."""
    masked = _STRING_LIT.sub(lambda m: " " * len(m[0]), text)
    start, depth, parts = 0, 0, []
    for i, ch in enumerate(masked):
        if depth == 0 and ch in ",)":
            parts.append(text[start:i].strip())
            if ch == ")":
                return parts
            start = i + 1
        elif ch in "({[":
            depth += 1
        elif ch in ")}]":
            depth -= 1
    return []


def _bindings(name, definition, call):
    params = re.search(r"\b" + re.escape(name) + r"\s*(?:=\s*(?:async\s*)?)?\(", definition)
    if not params:
        return {}
    values = {}
    for param, arg in zip(_arguments(definition[params.end():]), _arguments(call)):
        key = param.split(":")[0].strip().rstrip("?")
        if key.isidentifier() and arg:
            values[key] = redact(arg)[:300]
    return values


def _flow_lines(lines, start, end):
    """Only arguments and their upstream assignments, excluding neighbouring statements."""
    relevant = _backward_slice(lines, start, end) + list(range(start, end + 1))
    return redact("\n".join(lines[i] for i in relevant))


def request_properties(code, route):
    """Return direct property reads in the request body, never headers or surrounding code."""
    from analysis.parser import parse, walk, args, field, text
    tree = parse("request.ts", code)
    if not tree or tree.root_node.has_error:
        return {}
    for call in walk(tree.root_node):
        if call.type != "call_expression":
            continue
        inputs = args(call)
        if len(inputs) < 2 or text(inputs[0])[1:-1].split("?")[0] != route:
            continue
        body = inputs[1]
        if text(field(call, "function")) == "fetch":
            body = next((field(pair, "value") for pair in body.named_children
                         if text(field(pair, "key")).strip("'\"") == "body"), None)
        if body and text(field(body, "function")) == "JSON.stringify":
            values = args(body)
            body = values[0] if len(values) == 1 else None
        if not body or body.type != "object":
            continue
        properties = {}
        for pair in body.named_children:
            if pair.type != "pair":
                return {}
            key = text(field(pair, "key")).strip("'\"")
            value = field(pair, "value")
            if key in properties:
                return {}
            properties[key] = text(field(value, "property")) if value.type == "member_expression" else ""
        return properties
    return {}


def link_requests(files, sinks):
    """Match literal frontend requests to Next.js handlers and fields used by the outgoing call."""
    routes = {}
    for s in sinks:
        route = re.search(r"(?:^|/)(api/[^.]+?)(?:/route)?\.[jt]sx?$", s["file"])
        if route:
            routes.setdefault("/" + route[1], []).append(s)
    if not routes:
        return
    for path, text in files.items():
        if "/api/" not in text or not path.endswith((".ts", ".tsx", ".js", ".jsx")):
            continue
        lines = text.split("\n")
        for i, line in enumerate(lines):
            m = re.search(r"""\b(?:fetch|axios\.(?:post|put|patch))\s*\(\s*['"`](/api/[^'"`?]+)""", line)
            if not m or m[1] not in routes or line.strip().startswith(("//", "*")):
                continue
            end = _call_end(lines, i)
            payload = _flow_lines(lines, i, end)
            for s in routes[m[1]]:
                flow = s.get("flow", "")
                request_fields = set(s.get("ast", {}).get("request_fields", []))
                if not request_fields and not re.search(r"\b(?:req|request)\.(?:json\(|body)", flow):
                    continue
                keys = set(re.findall(r"""(?:[{,]\s*)['"]?(\w+)['"]?\s*:""", payload))
                # A destructured but unused field is not evidence of onward transfer.
                used = re.sub(r"\b(?:const|let|var)\s*\{[^}]*\}\s*=", "", flow)
                fields = sorted((keys - {"body", "headers", "method"}) & (request_fields or _idents(used)))
                if not fields:
                    continue
                links = s.setdefault("requests", [])
                if len(links) < 3:
                    properties = request_properties("\n".join(lines[i:end+1]), m[1])
                    links.append({"file": redact(path), "line": i + 1, "fields": fields,
                                  "properties": {k: properties[k] for k in fields if properties.get(k)},
                                  "text": payload[:1500]})


def _wrapper_calls(files, sink):
    """Hàm bọc: sink nằm trong hàm F (định nghĩa thấy được) → các chỗ gọi F( ở file khác."""
    lines = files[sink["file"]].split("\n")
    name = _enclosing_function(lines, sink["line"] - 1)
    if not name:
        return []
    call = re.compile(r"(?<![\w$.])%s\s*\(" % re.escape(name))
    start = sink["line"] - 1
    j = next(j for j in range(start, -1, -1) if _FUNC_DEF.search(lines[j]))
    signature = "\n".join(lines[j:min(start + 1, j + 8)])
    out = []
    for path in sorted(files):
        if name not in files[path]:
            continue
        # A named import with a different target must not link unrelated helpers.
        if path != sink["file"]:
            imports = re.findall(r"""import\s*\{([^}]+)\}\s*from\s*['"]([^'"]+)""", files[path])
            targets = [target for names, target in imports if name in re.split(r"[,\s]+", names)]
            if targets and not any(os.path.splitext(sink["file"])[0].endswith(
                    os.path.splitext(t)[0].lstrip("@./")) for t in targets):
                continue
        flines = files[path].split("\n")
        for i, line in enumerate(flines):
            definition = _FUNC_DEF.search(line)
            if line.lstrip().startswith(("//", "#", "*")) or _IMPORT_LINE.search(line):
                continue
            if definition and name in definition.groups():
                continue
            match = call.search(_STRING_LIT.sub(lambda m: " " * len(m[0]), line))
            if match:
                s = _sink_at(path, flines, i, sink["kind"], sink["endpoint"])
                if path == sink["file"] and i + 1 == sink["line"]:
                    continue
                args = "\n".join(flines[i:i + CALL_MAX])[match.end():]
                bindings = _bindings(name, signature, args)
                used = _idents(sink["flow"])
                bindings = {key: value for key, value in bindings.items() if key in used}
                s["bindings"] = [bindings] + sink.get("bindings", [])
                s["destination_flow"] = sink.get("destination_flow", sink["flow"])
                s["qua_ham"] = {"ten": name, "file": sink["file"], "line": sink["line"]}
                s["via"] = [{"file": sink["file"], "line": sink["line"]}] + sink.get("via", [])
                s["snippet"] += "\n// → %s:%d (%s)\n%s" % (
                    redact(sink["file"]), sink["line"], name, sink["snippet"][:3500])
                s["sources"].extend(row for row in sink["sources"] if row["text"] in sink["snippet"][:3500])
                out.append(s)
                if len(out) >= 5:
                    return out
    return out


def find_sinks(files: dict, *, skip_paths=()) -> list:
    """Tìm lời gọi mạng ra ngoài → [{"file", "line", "kind", "endpoint", "snippet", "tu_dong", "den_dong"}].
    kind ∈ ai_nuoc_ngoai · http_ngoai · analytics · email."""
    sinks = []
    for path in sorted(files):
        if path in skip_paths or path.lower().endswith((".json", ".jsonc", ".yaml", ".yml", ".xml", ".config", ".env.example")):
            continue
        lines = files[path].split("\n")
        hits = []
        ai_import = None
        urls = {}
        for i, line in enumerate(lines):
            if line.lstrip().startswith(("//", "#", "*")):
                continue
            m = _AI_IMPORT.search(line)
            if m:
                ai_import = ai_import or (i, m.group(1))
                continue
            if _SDK_IMPORT.search(line):  # dòng import SDK không phải lời gọi; sink là dòng gọi
                continue
            # Resolve named URL constants at the request, even far below the declaration.
            decl = re.search(r"""\b(?:const|let|var)\s+(\w+)\s*=\s*['"`](https?://[\w.-]+)""", line)
            if decl:
                host = decl[2].split("://")[1].lower()
                if not host.endswith(_NOT_FOREIGN + _SKIP_HTTP_HOSTS):
                    urls[decl[1]] = (i, "ai_nuoc_ngoai" if _AI_URL.search(host) else
                                     "email" if host.endswith(_EMAIL_HOSTS) else "http_ngoai", host)
                    if not re.search(r"\b(?:fetch|axios)\b", _code_only(line)):
                        continue
            request = re.search(r"\b(?:fetch|axios(?:\.\w+)?)\s*\(\s*(\w+)\s*[,)]", _code_only(line))
            if request and request[1] in urls:
                _, kind, host = urls[request[1]]
                hits.append((i, kind, host))
                continue
            sdk = sdk_endpoint(_code_only(line))
            if sdk:
                hits.append((i, *sdk))
                continue
            m = _AI_URL.search(line) or _AI_CALL.search(line)
            if m:
                hits.append((i, "ai_nuoc_ngoai", m.group(1)))
                continue
            m = _HTTP_CALL.search(line)
            if m:
                host = m.group(1).split("://", 1)[1].split(":")[0].lower()
                if not host.endswith(_NOT_FOREIGN) and not host.endswith(_SKIP_HTTP_HOSTS):
                    hits.append((i, "email" if host.endswith(_EMAIL_HOSTS) else "http_ngoai", host))
                continue
            code = _code_only(line)
            m = _ANALYTICS.search(code)
            if m:
                hits.append((i, "analytics", m.group(1).lower()))
                continue
            m = _EMAIL.search(code)
            if m:
                hits.append((i, "email", m.group(1).lower()))
        if ai_import and not any(k == "ai_nuoc_ngoai" for _, k, _ in hits):
            hits.append((ai_import[0], "ai_nuoc_ngoai", ai_import[1]))
        for i, kind, endpoint in sorted(hits):
            sinks.append(_sink_at(path, lines, i, kind, endpoint))
    out, seen = [], set()
    for root in sinks:
        queue = [(root, 0)]
        while queue:
            s, depth = queue.pop(0)
            key = (s["file"], s["line"], s["endpoint"])
            if key in seen:
                continue
            seen.add(key)
            out.append(s)
            if depth < 3:
                queue.extend((w, depth + 1) for w in _wrapper_calls(files, s))
    return out


_PROVIDERS = {
    "anthropic": r"\b(?:claude|anthropic)\b",
    "openai": r"\b(?:openai|chatgpt|gpt-\d)\b",
    "google": r"\bgemini\b",
}


def case_context(files, sinks, description):
    """Fragments may omit the wrapper definition. Keep hypotheses separate from verified code."""
    desc = redact(str(description or "")[:400])
    rows = []
    for path, text in files.items():
        for i, line in enumerate(text.split("\n"), 1):
            if line.strip() and not line.strip().startswith(("//", "/*", "*")):
                rows.append((path, i, line.strip()))
                if len(rows) > 40:
                    return
    providers = [k for k, pat in _PROVIDERS.items() if re.search(pat, desc, re.I)]
    if not sinks and len(providers) == 1:
        for path, i, line in rows:
            if re.search(r"\bmessages\s*:\s*\[.*\brole\s*:.*\bcontent\s*:", line):
                s = _sink_at(path, files[path].split("\n"), i - 1, "ai_nuoc_ngoai", providers[0])
                s["dich_tu_mo_ta"] = True
                sinks.append(s)
                break
    for s in sinks:
        if s["kind"] not in ("email", "ai_nuoc_ngoai"):
            continue
        s["mo_ta"] = desc
        if len(sinks) > 1 or s.get("via"):
            continue
        # Additional fragments are candidates for verification only, never automatic matches.
        parts = []
        for path, i, line in rows:
            if path == s["file"] and (s["tu_dong"] <= i <= s["den_dong"] or i in s["dong_lien_quan"]):
                continue
            if not re.search(r"\b(?:select|map|body|messages|system|content|role|to|email|phone|audio|roster|"
                             r"req|request|prompt|import|await)\b|\$\{", line, re.I):
                continue
            parts.append({"file": redact(path), "line": i, "text": redact(line)[:300]})
            if len(parts) >= 12:
                break
        s["fragments"] = parts


def _scope(text):
    """Normalize explicit purpose and subject references in a write or payload."""
    purpose = re.search(r"""(?:purpose|muc_dich|mucDich)['"]?\s*:\s*['"]([\w -]+)['"]""", text, re.I)
    actor = re.search(r"""(?:user_id|customer_id|subject_id|phone|email|sdt|userId)['"]?\s*:\s*([\w$]+)(?=\.|[,}\s]|$)""", text)
    return (normalize(purpose[1]).replace("-", "_").replace(" ", "_") if purpose else "",
            actor[1] if actor else "")


def _consent_gaps(files, tables):
    """Compare explicit processing scopes with consent writes, preserving each write separately."""
    writes, uses = [], []
    for path, text in files.items():
        if path.endswith((".sql", ".json")):
            continue
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if line.strip().startswith(("//", "/*", "*")):
                continue
            write = re.search(r"""\.from\(\s*['"]([\w.]+)['"]\s*\)\s*\.(?:insert|upsert)\(""", line)
            if write and normalize(write[1].split(".")[-1]) in tables:
                block = "\n".join(lines[i:_call_end(lines, i)+1])
                ref = re.search(r"\.(?:insert|upsert)\(\s*(\w+)\s*[,)]", block)
                if ref:
                    for j in range(i - 1, max(-1, i - SLICE_BACK), -1):
                        if _assigns(lines[j], ref[1]):
                            block = "\n".join(lines[j:min(i, _call_end(lines, j) + 1)])
                            break
                purpose, actor = _scope(block)
                writes.append((purpose, actor, path, _enclosing_function(lines, i)))
                continue
            if not re.search(r"\b(?:body|payload|send|process|upload|track)\b|audio/|MediaRecorder|recording|ghi_?am|cuoc_?goi", line, re.I):
                continue
            block = "\n".join(lines[i:_call_end(lines, i)+1])
            purpose, actor = _scope(block)
            recording = re.search(r"audio/|MediaRecorder|recording(?:Url|Data|_url|_data)|ghi_?am|cuoc_?goi", line, re.I)
            if recording and re.search(r"call|cuoc[-_]?goi|ghi[-_]?am|recording", path + " " + line, re.I):
                purpose = purpose or "call_recording"
            elif not purpose or not re.search(r"\b(?:body|payload|send|process|upload|track)\b", line, re.I):
                continue
            uses.append((purpose, actor, path, i + 1, _enclosing_function(lines, i)))
    gaps = []
    for purpose, actor, path, line, fn in uses:
        if not any(p == purpose and f == path and function == fn and actor and a == actor
                   for p, a, f, function in writes):
            gaps.append({"file": path, "line": line, "snippet": "Mục đích " + purpose +
                         (" · chủ thể " + actor if actor else "")})
    return gaps


# ---------------------------------------------------------------- consent

_CHECKED = re.compile(r"(defaultChecked(?!\s*=\s*\{\s*false\s*\})|checked\s*=\s*\{\s*true\s*\}|checked\s*=\s*['\"]checked['\"]|"
                      r"\bchecked\s*:\s*true|useState\(\s*true\s*\))")
_CONSENT_WORD = re.compile(r"(đồng ý|dong y|chấp nhận|chap nhan|điều khoản|dieu khoan|agree|consent|terms|privacy|"
                           r"nhận tin|nhan tin|bản tin|ban tin|khuyến mãi|khuyen mai|ưu đãi|uu dai|quảng cáo|quang cao|"
                           r"newsletter|marketing|subscribe|promotion|opt.?in)",
                           re.IGNORECASE)
# Ghi bản ghi đồng ý vào một bảng bất kỳ: .from("audit_logs").insert({ … "consent_granted" … })
_CONSENT_INSERT = re.compile(r"""\.from\(\s*['"]([\w.]+)['"]\s*\)\s*\.(?:insert|upsert)\((?=[^\n]*(?:consent|dong_y|đồng ý|dong y))""",
                             re.IGNORECASE)
_SILENCE = re.compile(r"(tiếp tục\s+(?:sử dụng|dùng|truy cập)|tiep tuc\s+(?:su dung|dung|truy cap)|"
                      r"by\s+continuing|continued\s+use)[^\n]{0,120}?(đồng ý|dong y|chấp nhận|chap nhan|agree|accept|consent)",
                      re.IGNORECASE)
_USER_COL = re.compile(r"(^|_)(user|nguoi_dung|khach_hang|khach|customer|profile|account|subject|data_subject|employee|member|hoc_vien)(_id|id)?($|_)"
                       r"|^uid$|^owner_id$"
                       # Email, SĐT định danh được chủ thể đã đồng ý ("ai"): ND356 Điều 6 yêu cầu kiểm chứng được
                       # chủ thể, thời điểm, nội dung đồng ý, không bắt buộc khoá là user_id.
                       r"|(^|_)(email|e_mail|phone|sdt|so_dt|so_dien_thoai|dien_thoai)($|_)")
_TIME_COL = re.compile(r"(_at$|^thoi_gian|^ngay_|_time$|timestamp|_date$)")
_VERSION_COL = re.compile(r"(version|phien_ban|policy_hash|terms_rev|consent_content|policy_content|notice_snapshot)")
# Cột đồng ý gắn trên bảng khác (vd users.terms_accepted_at). Hai mức:
# - chắc chắn: tên cột tự nói là đồng ý/điều khoản (marketing_consent, terms_version, opt_in…) → nhận bảng.
# - mơ hồ: accepted_at, agreed_at, policy_version cũng gặp ở bảng không liên quan tới đồng ý (hàng đợi email,
#   kết quả thi đấu, mẫu quy trình…) → chỉ nhận khi bảng có khoá người dùng VÀ đủ mốc thời gian + phiên bản
#   trong các cột đồng ý.
_EMBEDDED_STRONG = re.compile(r"(terms|consent|dong_y|dongy|dieu_khoan|privacy|chinh_sach|opt_?in)")
_EMBEDDED_WEAK = re.compile(r"(policy|agree|accept)")
# Tên bảng nhật ký đồng ý: consents, dong_y, user_agreements, terms_acceptances, marketing_opt_ins…
_CONSENT_TABLE = re.compile(r"(consent|dong_?y|agreement|acceptance|opt_?in)")
_USER_TABLE = re.compile(r"^(users?|profiles?|accounts?|customers?|members?|khach(_hang)?|nguoi_dung|hoc_vien|tai_khoan)$")


def find_consent(files: dict, columns: list) -> dict:
    """→ {"bang_consent": str|None, "du_3_truong": bool, "tich_san": [loc], "im_lang_dong_y": [loc]}.
    loc = {"file", "line", "snippet"}. Bảng consent đủ 3 trường = có khoá người dùng + mốc thời gian + phiên bản."""
    by_table = {}
    for c in columns:
        by_table.setdefault(c["table"], []).append(c["column"])
    logged = set()
    for text in files.values():
        for m in _CONSENT_INSERT.finditer(text):
            logged.add(normalize(m.group(1).split(".")[-1]))
    best, full = None, False
    complete = set()
    for table, cols in by_table.items():
        if _CONSENT_TABLE.search(table) or table in logged:
            ok = (any(_USER_COL.search(c) for c in cols) and any(_TIME_COL.search(c) for c in cols)
                  and any(_VERSION_COL.search(c) for c in cols))
        else:
            # Đồng ý lưu bằng cột ngay trên bảng người dùng: users(terms_accepted_at, terms_version)
            strong = [c for c in cols if _EMBEDDED_STRONG.search(c)]
            embedded = strong + [c for c in cols if c not in strong and _EMBEDDED_WEAK.search(c)]
            if not embedded:
                continue
            ok = ((_USER_TABLE.search(table) is not None or any(_USER_COL.search(c) for c in cols))
                  and any(_TIME_COL.search(c) for c in embedded) and any(_VERSION_COL.search(c) for c in embedded))
            if not strong and not ok:
                continue  # chỉ có cột mơ hồ mà không đủ 3 trường → không coi là nơi lưu đồng ý
        if ok:
            complete.add(table)
        if best is None or (ok and not full):
            best, full = table, ok
    tich_san, im_lang = [], []
    for path in sorted(files):
        lines = files[path].split("\n")
        for i, line in enumerate(lines):
            if _CHECKED.search(line):
                near = "\n".join(lines[max(0, i - 3): i + 4])
                if _CONSENT_WORD.search(near):
                    tich_san.append({"file": path, "line": i + 1, "snippet": redact(line.strip())})
            if _SILENCE.search(line):
                im_lang.append({"file": path, "line": i + 1, "snippet": redact(line.strip())})
    return {"thieu_pham_vi": _consent_gaps(files, complete) if complete else [],
            "bang_consent": best, "du_3_truong": full, "tich_san": tich_san, "im_lang_dong_y": im_lang}


# ---------------------------------------------------------------- repo và case

EXTS = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".sql", ".json", ".env.example")
MAX_BYTES = limit("AST_MAX_FILE_SIZE_KB", 500, 2048) * 1024


def load_repo(path: str) -> dict:
    """Inventory repository text without following symlinks or running the project."""
    out = Inventory()
    base = os.path.abspath(path)
    if not os.path.isdir(base):
        raise FileNotFoundError("không thấy thư mục repo: %s" % path)
    canonical = os.path.realpath(base)
    for root, dirs, names in os.walk(base):
        dirs[:] = sorted(d for d in dirs if not os.path.islink(os.path.join(root, d)))
        for name in sorted(names):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, base).replace(os.sep, "/")
            try:
                if SKIP_DIRS.intersection(rel.lower().split("/")[:-1]):
                    out.skip("generated", rel)
                    continue
                if (os.path.islink(full) or not os.path.isfile(full)
                        or os.path.commonpath([canonical, os.path.realpath(full)]) != canonical):
                    out.skip("link", rel)
                    continue
                out.read_file(rel, os.path.getsize(full), lambda: open(full, "rb"), MAX_BYTES)
            except (OSError, ValueError):
                out.skip("unreadable", rel)
    return out


def repo_columns(files: dict) -> list:
    """Cột lấy từ supabase/migrations/*.sql; repo không có thư mục đó thì lấy mọi file .sql."""
    sql = {p: t for p, t in files.items() if p.endswith(".sql") and "supabase/migrations/" in p}
    if not sql:
        sql = {p: t for p, t in files.items() if p.endswith(".sql")}
    cols = []
    for p in sorted(sql):
        cols += parse_sql(sql[p], p)
    return cols


def _schema_lines(columns: list) -> list:
    tables = {}
    for c in columns:
        tables.setdefault(c["table"], [])
        if c["column"] not in tables[c["table"]]:
            tables[c["table"]].append(c["column"])
    return ["%s(%s)" % (t, ", ".join(cs)) for t, cs in tables.items()]


def _describe(files: dict, name: str) -> str:
    pkg = files.get("package.json")
    if pkg:
        try:
            d = json.loads(pkg)
            if d.get("description"):
                return str(d["description"])[:200]
        except ValueError:
            pass
    return "Repo %s" % name


def case_from_repo(path: str) -> dict:
    """Dựng Case từ repo. code = các đoạn quanh sink và quanh dấu hiệu consent (đã lọc secret),
    để Case đọc lại bằng files_from_case cho cùng kết luận. Loại hình và quy mô không suy được từ code:
    để "khong_ro" / None cho người dùng xác nhận."""
    return case_from_files(load_repo(path), os.path.basename(os.path.abspath(path)))


def case_from_files(files: dict, name: str, *, sinks=None, consent=None) -> dict:
    """Như case_from_repo nhưng nhận file đã đọc sẵn {đường_dẫn: nội_dung} (vd từ file .zip, không ghi đĩa)."""
    columns = repo_columns(files)
    wanted = {}
    for s in (find_sinks(files) if sinks is None else sinks):
        for step in s.get("ast", {}).get("steps", []):
            wanted.setdefault(step["file"], set()).add(step["line"])
        wanted.setdefault(s["file"], set()).update(range(s["tu_dong"], s["den_dong"] + 1))
        wanted[s["file"]].update(s.get("dong_lien_quan") or [])
    if consent is None:
        consent = find_consent(files, columns)
    for loc in consent["tich_san"]:
        wanted.setdefault(loc["file"], set()).update(range(max(1, loc["line"] - 3), loc["line"] + 4))
    for loc in consent["im_lang_dong_y"]:
        wanted.setdefault(loc["file"], set()).add(loc["line"])
    for p, text in files.items():  # dòng ghi bản ghi đồng ý: giữ để Case đọc lại vẫn nhận ra bảng consent
        for m in _CONSENT_INSERT.finditer(text):
            wanted.setdefault(p, set()).add(text.count("\n", 0, m.start()) + 1)
    code = []
    for p in sorted(wanted):
        lines = files[p].split("\n")
        run = []
        for n in sorted(l for l in wanted[p] if 1 <= l <= len(lines)):
            if run and n != run[-1] + 1:
                code.append({"file": p, "line": run[0], "text": redact("\n".join(lines[run[0] - 1: run[-1]]))})
                run = []
            run.append(n)
        if run:
            code.append({"file": p, "line": run[0], "text": redact("\n".join(lines[run[0] - 1: run[-1]]))})
    return {"id": "repo:" + name, "mo_ta": _describe(files, name),
            "schema": _schema_lines(columns), "code": code,
            "loai_hinh": "khong_ro", "so_chu_the_luy_ke": None}


def files_from_case(case: dict) -> dict:
    """Dựng lại "file ảo" từ case["code"]: mỗi đoạn đặt đúng dòng bắt đầu của nó, dòng khác để trống."""
    files = {}
    for c in case.get("code") or []:
        if not isinstance(c, dict):
            continue
        path = str(c.get("file") or "input")
        try:
            start = max(1, int(c.get("line") or 1))
        except (TypeError, ValueError):
            start = 1
        buf = files.setdefault(path, [])
        for k, text in enumerate(str(c.get("text") or "").split("\n")):
            idx = start - 1 + k
            while len(buf) <= idx:
                buf.append("")
            buf[idx] = text
    return {p: "\n".join(lines) for p, lines in files.items()}


def columns_from_case(case: dict) -> list:
    cols = []
    for line in case.get("schema") or []:
        cols += parse_schema_line(str(line))
    return cols
