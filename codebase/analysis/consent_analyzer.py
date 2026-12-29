"""Evidence for consent is separate from fields handled by the application."""
import re
from .code_index import safe
from .file_inventory import test_file

PURPOSE = re.compile(r"""(?i)\b(?:processing_?purpose|purpose|muc_?dich)['"]?\s*[:=]\s*['"]([\w -]{1,60})['"]""")
BASIS = re.compile(r"""(?i)\b(?:legal_?basis|lawful_?basis|can_?cu_?xu_?ly)['"]?\s*[:=]\s*['"]([\w -]{1,60})['"]""")
ACTOR = re.compile(r"""(?i)\b(?:user|subject|customer|employee|data_?subject)_?id['"]?\s*[:=]\s*([\w$.]+)""")
ACTION = re.compile(r"(?i)\b(?:record|save|store|grant|check|has|revoke|withdraw)_?consent(?:async)?\s*\(|"
                    r"\b(?:consent(?:s|log|record)?|privacy_?acceptance)\s*\.\s*(?:insert|add|save|create|upsert)(?:async)?\(")
REVOKE = re.compile(r"(?i)withdraw|revok|(?:accepted|granted)\s*[:=]\s*false")
PROCESS = re.compile(r"(?i)\b(?:process|send|sendasync|post|upload|track|processdata|payload)\b")
PROPERTY = re.compile(r"(?i)consent|policy|privacy|accepted|agreed|purpose|version|subject|employee_id|user_id|terms|granted|revok|withdraw|content|dong_y|muc_dich|phien_ban")


def capture(pattern, line):
    found = pattern.search(line)
    return found[1].strip() if found else ""


def assess(consent, files, columns, sinks, repository):
    rows, purposes, bases = [], set(), set()
    observed = False
    table = consent.get("bang_consent")
    for col in columns:
        if (col["table"] == table and PROPERTY.search(col["column"]) and col.get("file")
                and not test_file(col["file"])):
            rows.append(dict(file=col["file"], line=col.get("line"), snippet=table + "." + col["column"]))
    issues = []
    for path, src in files.items():
        if test_file(path) or not re.search(r"(?i)consent|legal_?basis|lawful_?basis|purpose|muc_?dich", src):
            continue
        events = {}
        for i, line in enumerate(src.splitlines(), 1):
            line = line.strip()
            if not line or line.startswith(("//", "#", "--", "/*", "*")) or len(line) > 2000:
                continue
            if re.search(r"^(?:(?:public|private|static|async|protected)\s+)*(?:def|function|func|void|class|fun)\s", line):
                events.clear()
            purpose = capture(PURPOSE, line).lower()
            basis = capture(BASIS, line).lower()
            action = ACTION.search(line)
            if basis and not (purpose or action or re.search(r"(?i)personal_?data|privacy|processing|consent", line)):
                basis = ""
            if not (action or basis or purpose and PROCESS.search(line)):
                continue
            subject = capture(ACTOR, line)
            if basis:
                bases.add(basis)
            if purpose:
                purposes.add(purpose)
            row = dict(file=path, line=i, snippet=safe(line)[:280])
            if action or basis:
                observed = True
                if len(rows) < 10:
                    rows.append(row)
            if action and purpose and subject:
                events[subject, purpose] = not (REVOKE.search(line) or re.match(r"(?i)(?:check|has)", action[0]))
            elif purpose and PROCESS.search(line) and (events or basis == "consent"):
                observed = True
                if not subject or not events.get((subject, purpose)):
                    issues.append(dict(file=path, line=i, snippet="Chưa nối được chủ thể và sự đồng ý còn hiệu lực cho mục đích " + purpose))
    if any("identity_document" in s.get("ir", {}).get("fields", []) for s in sinks):
        purposes.add("xử lý ảnh giấy tờ định danh")
    external = any(re.search(r"(?i)onetrust|cookiebot|didomi|consentmanager|consent[_-]?service|consent[_-]?api", code)
                   for path, code in files.items() if not test_file(path))
    consent.update(repository=repository, observed=observed, external_consent=external, evidence=rows[:10], purposes=sorted(purposes)[:10],
                   bases=sorted(bases)[:10], scope_review=issues[:8],
                   has_processing=any("identity_document" in s.get("ir", {}).get("fields", []) for s in sinks))


# A notice about accepting terms is not itself consent to personal data processing.
TERMS = re.compile(r"điều khoản|terms (?:of|and)|terms\b|điều kiện sử dụng", re.I)
PRIVACY = re.compile(r"consent|privacy|personal.?data|data.?protection|dữ liệu cá nhân|quyền riêng tư|chính sách bảo mật|opt.?in", re.I)
AUTH = re.compile(r"\.auth\.(?:signInWithOAuth|signUp|signInWithOtp)$")
TRIGGER = re.compile(r"\bcreate\s+(?:or\s+replace\s+)?trigger\s+(?P<trigger>\w+)\s+after\s+insert\s+on\s+auth\.users"
                     r"\s+for\s+each\s+row\s+execute\s+(?:function|procedure)\s+([\w.]+)\s*\(", re.I)
FUNCTION = re.compile(r"\bcreate\s+(?:or\s+replace\s+)?function\s+([\w.]+)\s*\(\s*\)[^;]{0,800}?"
                      r"\bas\s+(\$\w*\$)(.*?)\2", re.I | re.S)
PROFILE_WRITE = re.compile(r"\binsert\s+into\s+[\w.]+\s*\([^;]{0,800}?\)\s*values\s*\([^;]{0,1600}?"
                           r"\bnew\.(?:email|phone)\b", re.I)


def _sql_profile(files):
    """Match an auth.users trigger to its named function, even across migrations."""
    triggers, definitions = {}, {}
    drop = re.compile(r"\bdrop\s+trigger\s+(?:if\s+exists\s+)?(\w+)\s+on\s+auth\.users", re.I)
    for path in sorted(files):
        if not path.endswith(".sql") or test_file(path):
            continue
        sql = re.sub(r"--[^\n]*|/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m[0]), files[path], flags=re.S)
        events = sorted([*TRIGGER.finditer(sql), *drop.finditer(sql)], key=lambda m: m.start())
        for match in events:
            if match.re is drop:
                triggers.pop(match[1].lower(), None)
            else:
                triggers[match["trigger"].lower()] = (match[2].lower(), path, sql, match)
        for fn in FUNCTION.finditer(sql):
            definitions[fn[1].lower()] = (path, sql, fn)
    for name, path, sql, trigger in triggers.values():
        if name not in definitions:
            continue
        file, source, fn = definitions[name]
        write = PROFILE_WRITE.search(fn[3])
        if write:
            return [
                dict(file=path, line=sql.count("\n", 0, trigger.start()) + 1,
                     snippet=safe(trigger[0].rstrip("("))[:250], role="Tạo hồ sơ sau đăng ký"),
                dict(file=file, line=source.count("\n", 0, fn.start(3) + write.start()) + 1,
                     snippet=safe(write[0])[:400], role="Ghi dữ liệu cá nhân vào hồ sơ"),
            ]
    return []


def registration_review(index, files, consent):
    """Require a rendered notice and a bound auth action in the same component."""
    from .parser import text, field, walk
    from .symbols import ancestor, FUNCTIONS
    for path, tree in index.trees.items():
        if test_file(path) or tree.root_node.has_error or ".auth." not in files[path]:
            continue
        components = set()
        for node in walk(tree.root_node):
            if node.type != "jsx_attribute" or not re.match(r"on(?:Click|Submit)\s*=", text(node)):
                continue
            component = ancestor(node, FUNCTIONS)
            # A list of login providers may render buttons inside an inline map callback.
            while component and component.type == "arrow_function" and component.parent.type == "arguments":
                component = ancestor(component, FUNCTIONS)
            if component:
                components.add(component)
        for component in sorted(components, key=lambda n: n.start_byte):
            scope = list(walk(component))
            notice = next((n for n in scope if n.type == "jsx_text" and TERMS.search(text(n))), None)
            handlers = [n for n in scope if n.type == "jsx_attribute" and
                        re.match(r"on(?:Click|Submit)\s*=", text(n))]
            auth = [n for n in scope if n.type == "call_expression" and AUTH.search(text(field(n, "function")))]
            if not handlers or not auth:
                continue
            action = None
            for call in auth:
                fn = ancestor(call, FUNCTIONS)
                name = text(field(fn, "name"))
                if not name and fn and fn.parent and fn.parent.type == "variable_declarator":
                    name = text(field(fn.parent, "name"))
                if any(h.start_byte <= call.start_byte < h.end_byte or
                       name and any(text(c) == name and c.type == "identifier" for c in walk(h))
                       for h in handlers):
                    action = call
                    break
            if not action:
                continue
            def row(node, role):
                snippet = text(node).strip().splitlines()[0][:240]
                offset = len(text(node)) - len(text(node).lstrip())
                return dict(file=path, line=node.start_point.row + 1 + text(node)[:offset].count("\n"),
                            snippet=safe(snippet), role=role)
            rows = [row(action, "Đăng nhập hoặc đăng ký")]
            if notice:
                rows.insert(0, row(notice, "Thông báo điều khoản"))
                consent["im_lang_dong_y"] = [r for r in consent["im_lang_dong_y"]
                    if (r["file"], r["line"]) != (path, rows[0]["line"]) or PRIVACY.search(r["snippet"])]
            elif not text(field(action, "function")).endswith(".signUp"):
                continue
            consent["notice"] = rows
            consent["terms_notice"] = bool(notice)
            if PRIVACY.search(text(component)) or re.search(r"(?i)checkbox|<switch\b", text(component)):
                return
            if consent.get("du_3_truong"):
                return
            linked = _sql_profile(files)
            if linked:
                consent["profile_write"] = linked
                return
