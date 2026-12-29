"""Công cụ của bài toán — mỗi công cụ một hàm @tool (khung tự ghi vào trace). Khớp bảng công cụ ở spec.md §4.

| Công cụ            | Input                                   | Output                                 | Tác động ra ngoài? |
|--------------------|-----------------------------------------|----------------------------------------|--------------------|
| scan_repo          | đường dẫn repo                          | ngữ cảnh: case, files, cột, sink, consent | Không (chỉ đọc đĩa) |
| scan_case          | Case JSON                               | ngữ cảnh như trên                      | Không              |
| classify_columns   | cột, mô tả app, chế độ                  | nhóm dữ liệu + độ tin cậy mỗi cột      | Gửi TÊN CỘT ra model (chế độ hybrid) |
| verify_paths       | sink, cột cá nhân, chế độ               | đường đi có mang dữ liệu cá nhân không | Gửi đoạn code ĐÃ LỌC SECRET ra model (hybrid) |
| apply_rules        | case, nhãn cột, đường đi, consent       | C1/C2/C3 + căn cứ + bằng chứng         | Không              |
| draft_dpia         | kết luận                                | BẢN NHÁP hồ sơ (markdown)              | Không — không gửi, không nộp; người chịu trách nhiệm duyệt |
"""
from analysis.context import build
from analysis import ai_extractor
from tracing import note, decision
import os
import json
from copy import deepcopy
import classify
import rules
import scanner
import verify
from tracing import tool, TOOLS  # noqa: F401

MAX_STEPS = 5  # số sink tối đa gửi model kiểm chứng trong một lần quét


def _line_of(files, path, line):
    lines = (files.get(path) or "").split("\n")
    return lines[line - 1].strip()[:200] if 1 <= line <= len(lines) else ""


def _context(case, files, columns, *, fragments=False, entries=None):
    coverage = {}
    sinks, consent = build(files, case, fragments, columns, entries, coverage)
    case = dict(case)
    case.pop("coverage", None)
    if not fragments or set(coverage["methods"]) - {"native", "regex", "schema"}:
        case["coverage"] = coverage
    note("analysis: AST=%d, fallback=%d" % (sum("ast" in s for s in sinks),
                                          sum("fallback" in s for s in sinks)))
    for s in sinks:
        s["dong"] = s["snippet"] if s.get("generic") or s.get("candidate") else scanner.redact(_line_of(files, s["file"], s["line"]))
    return {"case": case, "files": files, "columns": columns, "sinks": sinks,
            "consent": consent, "coverage": coverage}


@tool
def scan_repo(path: str) -> dict:
    """scan_repo · input: đường dẫn thư mục repo · output: ngữ cảnh {case, files, columns, sinks, consent}
    (cột kèm file + dòng). Chỉ đọc mã nguồn, không chạy app, không gọi endpoint. Không tác động ra ngoài."""
    files = scanner.load_repo(path)
    return repo_context(files, os.path.basename(os.path.abspath(path)))


def repo_context(files, name):
    ctx = _context({}, files, scanner.repo_columns(files))
    ctx["case"] = scanner.case_from_files(files, name, sinks=ctx["sinks"], consent=ctx["consent"])
    ctx["case"]["coverage"] = ctx["coverage"]
    ctx["case"]["schema"] = scanner._schema_lines(ctx["columns"])
    return ctx


@tool
def scan_case(case: dict) -> dict:
    """scan_case · input: Case JSON (mo_ta, schema, code, loai_hinh, so_chu_the_luy_ke) · output: ngữ cảnh như scan_repo.
    Không tác động ra ngoài."""
    return _context(case, scanner.files_from_case(case), scanner.columns_from_case(case), fragments=True)


@tool
def classify_columns(columns: list, mo_ta: str, mode: str) -> list:
    """classify_columns · input: cột, mô tả app, chế độ (rule | hybrid) · output: [{table, column, nhom, do_tin_cay}].
    rule: so từ khoá, không gọi model. hybrid: 1 lần gọi model, chỉ gửi tên bảng / tên cột / mô tả. Không ghi dữ liệu."""
    labels = classify.classify_rule(columns, mo_ta) if mode == "rule" else classify.classify_llm(columns, mo_ta)
    for lab, col in zip(labels, columns):
        lab["file"], lab["line"] = col.get("file"), col.get("line")
    return labels


def rank_sinks(sinks, pii_columns):
    """Prioritize reachable calls and data dependencies, independent of benchmark labels."""
    ranked = []
    for number, sink in enumerate(sinks, 1):
        ast = sink.get("ast", {})
        fields = " ".join(ast.get("fields", ()))
        distance = sink.get("distance")
        weights = {
            "identity_document": 80 if "identity_document" in ast.get("fields", []) else 0,
            "candidate": -20 if sink.get("candidate") else 0,
            "subject_link": 32 if ast.get("subject_proofs") else 0,
            "form_input": 12 if ast.get("form_input") else 0,
            "database_payload": 20 if ast.get("payload_fields") else 0,
            "entry": 35 if sink.get("entry") else 0,
            "reachable": max(1, 20 - distance * 3) if distance is not None else 0,
            "personal": 30 if verify.pii_in_snippet(fields, pii_columns) or verify.pii_fields_in_code(fields) else 0,
            "linked": 15 if sink.get("requests") or sink.get("call_sites") else 0,
            "recipient": 20 if sink.get("kind") == "email" and verify._recipient(sink) == "dong" else 0,
            "resolved": 5 if ast and not ast.get("flags") else 0,
        }
        ranked.append((sum(weights.values()), number, sink, [k for k, v in weights.items() if v]))
    # Decay repeated variants of a single call site. Keep each invocation's own evidence.
    seen = {}
    diversified = []
    for score, number, sink, factors in sorted(ranked, key=lambda item: -item[0]):
        steps = sink.get("ast", {}).get("steps", [])
        location = (sink.get("file"), sink.get("line"), steps[-1].get("column_byte") if steps else number)
        count = seen.get(location, 0)
        seen[location] = count + 1
        if count:
            factors.append("repeat_penalty")
        diversified.append((score - count * 20, number, sink, factors))
    return sorted(diversified, key=lambda item: -item[0])


def _diagnose(rank, item, res=None):
    score, number, sink, factors = item
    ast = sink.get("ast", {})
    info = res or {}
    stages, omitted = verify.audit(sink)
    decision(sink_id="sink_%03d" % number, rank=rank, score=score, factors=factors,
             flags=ast.get("flags", []), distance=sink.get("distance"),
             evidence_stages=info.get("evidence_stages", list(stages)), omitted_stages=info.get("omitted_stages", omitted),
             control_flags=ast.get("control_flags", []),
             contact_proof=bool(info.get("contact_proof")), part_count=len(ast.get("parts", [])),
             flow_role=sink.get("flow_role", "primary"), endpoint_id=sink.get("endpoint_id"),
             database_link=bool(ast.get("payload_fields")), payload_flags=ast.get("payload_flags", []),
             retry_skipped=info.get("retry_skipped"), service_identity=bool(ast.get("service_identity")),
             first_gap=info.get("first_gap"), gap=verify.evidence_gap(sink, info) if res else None,
             reused=bool(info.get("_reused")), selected=res is not None, reason=verify.reason_code(info) if res is not None else "budget",
             method="cache" if info.get("_reused") else ("model" if info.get("_asked", True) else "static") if res is not None else "skipped",
             evidence_status=info.get("evidence_status"), second_pass=bool(info.get("second_pass")),
             fragments=len(sink.get("fragments", [])), request_link=bool(sink.get("requests")))


@tool
def verify_paths(sinks: list, pii_columns: list, mode: str) -> list:
    """verify_paths · input: sink, cột cá nhân, chế độ · output: [{xac_nhan, truong_ca_nhan, nguon, sink}].
    rule: sink nhắc tên cột cá nhân → hệ thống gửi. hybrid: hỏi model từng sink (tối đa MAX_STEPS), đoạn code đã lọc secret.
    Không ghi dữ liệu."""
    out = []
    ranked = rank_sinks(sinks, pii_columns)
    asked = 0
    endpoints, cache = {}, {}
    unchecked = 0
    for rank, item in enumerate(ranked, 1):
        s = item[2]
        endpoint = (s.get("kind"), s.get("endpoint"))
        s["endpoint_id"] = endpoints.setdefault(endpoint, "dest_%02d" % (len(endpoints) + 1))
        s["sink_id"] = "sink_%03d" % item[1]
        ast = s.get("ast")
        static = verify.verify_path_rule(s, pii_columns) if mode == "rule" or ast else None
        certain = (ast and not ast["flags"] and not ast.get("indirect") and static.get("nguon") == "he_thong"
                   and verify.pii_fields_in_code(" ".join(ast["fields"]))
                   and any(x["operation"] == "property" for x in ast["steps"])
                   and not s.get("dich_tu_mo_ta"))
        if static and (static.get("contact_proof") or static.get("linked_profile") or static.get("database_payload")
                       or static.get("subject_link") or (static.get("form_only") and ast and ast.get("form_input"))):
            certain = True
        if ast and s.get("kind") == "email" and verify._recipient(s) == "dong" and ast.get("recipient_fields"):
            certain = static.get("nguon") == "he_thong"
        if s.get("generic") and ast["flags"]:
            certain = not ai_extractor.review(s)
        if mode == "rule" or certain:
            res = static
            res["_asked"] = False
        else:
            # Reuse only within one request, with identical endpoint, evidence and bindings.
            fingerprint = json.dumps(
                [endpoint, verify.evidence_text(s), verify._recipient(s) if s.get("kind") == "email" else "",
                 {k: s.get(k) for k in ("file", "line", "flow_role", "bindings", "via", "requests",
                                       "sources", "fragments", "expansion", "call_sites", "dich_tu_mo_ta")},
                 s.get("flow"), {k: (ast or {}).get(k) for k in (
                     "flags", "fields", "payload_fields", "payload_flags", "request_fields", "recipient_fields")}],
                sort_keys=True, ensure_ascii=False)
            if fingerprint in cache:
                res = dict(deepcopy(cache[fingerprint]), _reused=True, _asked=False, second_pass=False)
                res.pop("retry_skipped", None)
            elif asked >= MAX_STEPS or not s.get("_preview_allowed", True):
                _diagnose(rank, item)
                unchecked += 1
                continue
            else:
                asked += 1
                res = ai_extractor.extract(s) if ai_extractor.review(s) else verify.verify_path_llm(s, pii_columns)
                # Identical missing evidence stays unresolved. Do not cache malformed replies.
                if verify.reason_code(res) not in ("invalid_reply", "quote_mismatch", "unlinked_quotes"):
                    cache[fingerprint] = deepcopy(res)
        status = ("INSUFFICIENT" if res.get("thieu_bang_chung") or
                  (res["xac_nhan"] and res["nguon"] == "khong_ro") else
                  "VERIFIED" if res["xac_nhan"] else "NO_PERSONAL_DATA")
        res.setdefault("evidence_status", status)
        note("C1 %s:%s %s · %s" % (s.get("file"), s.get("line"), res["evidence_status"],
                                     res.get("thieu_bang_chung", "AST" if certain else mode)))
        _diagnose(rank, item, res)
        res["sink"] = s
        out.append(res)
    # A wrapper declaration and its calls represent the same endpoint. A resolved
    # caller supersedes an unknown parameter, but never hide other unresolved callers.
    resolved = {(via["file"], via["line"]) for p in out if not p.get("thieu_bang_chung")
                and p["sink"]["kind"] == "email" and verify._recipient(p["sink"]) != "khong_ro"
                for via in p["sink"].get("via", [])}
    for path in out:
        sink = path["sink"]
        if (sink["kind"] == "email" and path.get("thieu_bang_chung")
                and (sink["file"], sink["line"]) in resolved):
            path["resolved_by_caller"] = True
    if unchecked and out:
        out[0]["unchecked_count"] = unchecked
    return out


@tool
def apply_rules(case: dict, labels: list, paths: list, consent: dict) -> dict:
    """apply_rules · input: case, nhãn cột, đường đi, consent · output: {C1, C2, C3} mỗi cái có trang_thai, can_cu,
    bang_chung, han_chot, muc_phat, giai_thich. Chạy bằng code, không gọi model; mã căn cứ chỉ lấy từ data/legal. Không tác động ra ngoài."""
    return rules.evaluate(case, labels, paths, consent)


@tool
def draft_dpia(findings: dict) -> str:
    """draft_dpia · input: kết luận C1/C2/C3 · output: BẢN NHÁP markdown hồ sơ đánh giá tác động.
    KHÔNG gửi, KHÔNG nộp lên đâu cả — người chịu trách nhiệm duyệt và tự nộp."""
    lines = ["BẢN NHÁP — chờ người chịu trách nhiệm duyệt. Không phải hồ sơ đã nộp.", ""]
    c1 = findings.get("C1", {})
    if c1.get("trang_thai") == "KICH_HOAT":
        lines.append("## Hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới (%s)" % ", ".join(c1["can_cu"]))
        for ev in c1.get("bang_chung", []):
            lines.append("- Dòng chuyển: `%s:%s` → %s · trường: %s"
                         % (ev.get("file"), ev.get("line"), ev.get("dich"), ", ".join(ev.get("truong_ca_nhan") or []) or "__"))
        lines += ["- Mục đích chuyển: __", "- Bên nhận, quốc gia: __", "- Biện pháp bảo vệ: __",
                  "- Hạn gửi: %s" % c1.get("han_chot"), ""]
    c3 = findings.get("C3", {})
    if c3.get("trang_thai") in ("MAT_MIEN_TRU", "KHONG_THUOC_DIEN_MIEN"):
        lines.append("## Hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (Luat91 D21)")
        lines.append("- Nhóm dữ liệu nhạy cảm: %s" % (", ".join(c3.get("nhom_nhay_cam") or []) or "không"))
        lines += ["- Mục đích xử lý: __", "- Thời gian lưu: __", ""]
    if c1.get("evidence_scope") == "partial":
        lines.append("Phạm vi phân tích có giới hạn. Kiểm tra các tệp và luồng chưa xác minh trước khi sử dụng.")
    if len(lines) == 2:
        lines.append("Không có nghĩa vụ lập hồ sơ nào được xác định là đã phát sinh.")
    return "\n".join(lines)
