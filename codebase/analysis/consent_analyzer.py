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
    consent.update(repository=repository, observed=observed, evidence=rows[:10], purposes=sorted(purposes)[:10],
                   bases=sorted(bases)[:10], scope_review=issues[:8],
                   has_processing=any("identity_document" in s.get("ir", {}).get("fields", []) for s in sinks))
