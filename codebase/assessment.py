"""Guided web assessment. Keep scan findings independent of self-reported answers."""
from datetime import date, datetime, timedelta, timezone

import rules

UNKNOWN = "Chưa rõ"
YES_NO = {"yes": "Có", "no": "Không"}
REFERENCES = {
    "C1": "Điều 20 Luật 91/2025/QH15 · Điều 17–18 Nghị định 356/2025/NĐ-CP",
    "C2": "Điều 9, 19 Luật 91/2025/QH15 · Điều 6 Nghị định 356/2025/NĐ-CP",
    "C3": "Điều 38 Luật 91/2025/QH15 · Điều 41 Nghị định 356/2025/NĐ-CP",
}


def today():
    return datetime.now(timezone(timedelta(hours=7))).date()


def questions(findings):
    rows = []

    def ask(group, key, title, options=None, when=None, hint=""):
        rows.append(dict(group=group, key=key, title=title, hint=hint, when=when or {},
                         options={**(options or YES_NO), "unknown": UNKNOWN} if key != "first" else None))

    c1, c2 = findings["C1"], findings["C2"]
    if c1["trang_thai"] != "KHONG_KICH_HOAT" or c1.get("evidence_scope") == "partial":
        ask("C1", "transfer", "Đơn vị đã gửi dữ liệu cá nhân thật ra nước ngoài hoặc dùng nền tảng ở nước ngoài để xử lý dữ liệu thu thập tại Việt Nam chưa?",
            {"yes": "Đã sử dụng với dữ liệu thật", "test": "Chỉ thử với dữ liệu giả", "no": "Chưa chuyển"},
            hint="Kiểm tra nhật ký gửi, bên nhận và nơi xử lý của nhà cung cấp. Nếu chỉ biết tên dịch vụ, chọn Chưa rõ.")
        ask("C1", "owner", "Dữ liệu được chuyển thuộc về ai?",
            {"client": "Khách hàng", "staff": "Nhân viên", "mixed": "Nhiều nhóm hoặc đối tượng khác"},
            {"transfer": "yes"})
        ask("C1", "purpose", "Dữ liệu được chuyển để làm gì?",
            {"service": "Thực hiện giao dịch hoặc cung cấp dịch vụ", "ads": "Tiếp thị",
             "storage": "Lưu trữ", "other": "Nhiều mục đích hoặc mục đích khác"}, {"transfer": "yes"})
        ask("C1", "scope", "Đơn vị đã có kết quả rà soát về việc phải nộp hồ sơ cho hoạt động này chưa?",
            {"required": "Đã xác định phải nộp", "exempt": "Có tài liệu xác định được miễn"},
            {"transfer": "yes"}, "Tìm ý kiến pháp chế hoặc hồ sơ nội bộ. Nếu chưa có, cứ chọn Chưa rõ. LexFlow vẫn ước tính mốc cần kiểm tra.")
        for key, title, options in [
            ("first", "Ngày đầu tiên đơn vị chuyển dữ liệu thật là ngày nào?", None),
            ("filed", "Đơn vị đã gửi hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới chưa?",
             {"yes": "Đã gửi và có biên nhận", "preparing": "Đang chuẩn bị", "no": "Chưa gửi"}),
        ]:
            ask("C1", key, title, options, {"transfer": "yes", "scope": ["required", "unknown"]},
                "Có thể để trống nếu chưa biết ngày. Kiểm tra nhật ký vận hành đầu tiên." if key == "first" else
                "Hồ sơ này mô tả dữ liệu được chuyển, bên nhận, rủi ro và cách bảo vệ. Hỏi người phụ trách hồ sơ của đơn vị.")
    if c2["trang_thai"] != "KHONG_KICH_HOAT" or c2.get("bang_chung") or c2.get("evidence_scope") == "partial":
        ask("C2", "basis", "Đơn vị xử lý dữ liệu cá nhân trong luồng này theo cách nào?",
            {"consent": "Dựa vào lựa chọn đồng ý của từng người", "other": "Thực hiện thỏa thuận hoặc có lý do khác",
             "mixed": "Có nhiều mục đích với cách xử lý khác nhau", "none": "Chưa xin đồng ý và chưa xác định lý do khác"},
            hint="Ví dụ, gửi xác nhận đặt sân và gửi quảng cáo là hai mục đích cần kiểm tra riêng.")
        ask("C2", "choice", "Mỗi người có tự chọn đồng ý cho từng mục đích trước khi xử lý không?",
            when={"basis": "consent"}, hint="Nếu ô được tích sẵn hoặc hệ thống coi im lặng là đồng ý, chọn Không.")
        ask("C2", "record", "Có thể tra được ai đã đồng ý, khi nào và nội dung họ đã chấp thuận không?",
            when={"basis": "consent"}, hint="Tính cả nhật ký hoặc hồ sơ được lưu ở hệ thống khác.")
    ask("C3", "processing", "Đơn vị có cung cấp dịch vụ xử lý dữ liệu cá nhân cho bên khác không?",
        hint="Ví dụ, đơn vị nhận xử lý bảng lương theo yêu cầu của doanh nghiệp khác.")
    return rows


def validate(findings, raw, now):
    if not isinstance(raw, dict):
        raise ValueError("Cần cung cấp câu trả lời.")
    answers, log = {}, []
    for q in questions(findings):
        if not all(answers.get(k) in (v if isinstance(v, list) else [v]) for k, v in q["when"].items()):
            continue
        key = q["key"]
        value = raw.get(key)
        if q["options"]:
            if not isinstance(value, str) or value not in q["options"]:
                raise ValueError("Chọn câu trả lời hoặc Chưa rõ cho từng câu hỏi.")
            label = q["options"][value]
        else:
            if value is None or value == "":
                continue
            if not isinstance(value, str):
                raise ValueError("Ngày không hợp lệ.")
            try:
                value = date.fromisoformat(value)
            except ValueError:
                raise ValueError("Ngày không hợp lệ.") from None
            if value > now:
                raise ValueError("Ngày chuyển đầu tiên không thể ở tương lai.")
            label = value.strftime("%d/%m/%Y")
        answers[key] = value
        log.append(dict(group=q["group"], title=q["title"], answer=label))
    return answers, log


def outcome(title, reason, action, tone="warning"):
    return dict(title=title, reason=reason, action=action, tone=tone)


def transfer(a, now):
    if not a.get("transfer"):
        return outcome("Chưa thấy luồng chuyển", "Chưa phát hiện luồng phù hợp trong mã đã quét.",
                       "Kiểm tra lại khi thay đổi dịch vụ hoặc nơi lưu trữ.", "neutral")
    if a["transfer"] in ("test", "no"):
        return outcome("Chưa ghi nhận chuyển dữ liệu thật", "Theo khai báo, luồng này chưa chuyển dữ liệu cá nhân thật.",
                       "Kiểm tra lại cấu hình và bên nhận trước khi đưa vào vận hành.", "neutral")
    if a["transfer"] == "unknown":
        return outcome("Chưa rõ nơi xử lý", "Mã nguồn chưa chứng minh việc chuyển trên thực tế.",
                       "Đối chiếu nhật ký gửi và hợp đồng dịch vụ để xác định dữ liệu, bên nhận và quốc gia xử lý.")
    if a["scope"] == "exempt":
        return outcome("Đã khai báo có tài liệu miễn", "LexFlow chưa kiểm chứng tài liệu hoặc phạm vi miễn.",
                       "Lưu căn cứ miễn và đối chiếu từng hoạt động với khoản 6 Điều 20 và khoản 3 Điều 17 Nghị định 356.")
    candidate = a["owner"] == "staff" and a["purpose"] == "storage"
    check = ("Kiểm tra ngoại lệ khi đơn vị lưu dữ liệu nhân viên của mình trên dịch vụ đám mây. " if candidate else "")
    if a["purpose"] == "ads":
        check += "Đối chiếu riêng việc đồng ý nhận quảng cáo. "
    if a["filed"] == "yes":
        return outcome("Đã khai báo gửi hồ sơ", "Chưa kiểm chứng thời điểm nộp và phạm vi hồ sơ.",
                       check + "Đối chiếu ngày trên biên nhận, bên nhận và dữ liệu trong hồ sơ với hoạt động thực tế.", "neutral")
    deadline = a["first"] + timedelta(days=60) if a.get("first") else None
    delta = (deadline - now).days if deadline else None
    timing = ("Mốc 60 ngày dự kiến là " + deadline.strftime("%d/%m/%Y") + ". " if deadline else
              "Chưa có ngày chuyển đầu tiên để tính mốc 60 ngày. ")
    if a["scope"] == "unknown" or a["filed"] == "unknown":
        return outcome("Cần kiểm tra ngay" if deadline and delta < 0 else "Cần đối chiếu hồ sơ",
                       timing + "Chưa rõ nghĩa vụ hoặc tình trạng nộp.",
                       check + "Tìm biên nhận và nhờ người phụ trách kiểm tra ngoại lệ trước khi xác định quá hạn.")
    action = check + "Đối chiếu ngày bắt đầu, lập và gửi hồ sơ cho cơ quan chuyên trách, sau đó lưu biên nhận."
    if not deadline:
        return outcome("Chưa xác định được hạn", timing, action)
    if delta < 0:
        return outcome("Có dấu hiệu quá hạn nộp hồ sơ", timing + "Theo khai báo, đơn vị phải nộp và chưa gửi hồ sơ.",
                       "Kiểm tra ngay cách tính hạn và ngày nghỉ với người phụ trách. " + action, "alert")
    return outcome("Cần nộp hồ sơ", timing + ("Đến mốc hôm nay." if not delta else f"Còn {delta} ngày đến mốc này."), action)


def consent(a, finding):
    if finding["trang_thai"] == "KICH_HOAT_NANG":
        return outcome("Kiểm tra ngay cách xin đồng ý", finding["giai_thich"],
                       "Bỏ lựa chọn tích sẵn hoặc việc coi im lặng là đồng ý. Kiểm thử lại và lưu lựa chọn chủ động.", "alert")
    if not a.get("basis"):
        return outcome("Chưa thấy vấn đề trong phạm vi quét", finding["giai_thich"],
                       "Đối chiếu biểu mẫu và nhật ký thực tế khi thay đổi mục đích.", "neutral")
    if a["basis"] != "consent":
        return outcome("Cần làm rõ căn cứ xử lý", "Chưa xác định căn cứ phù hợp với từng mục đích.",
                       "Liệt kê mục đích, kiểm tra thỏa thuận và trường hợp tại Điều 19. Nếu cần đồng ý, xin và lưu trước khi xử lý.",
                       "alert" if a["basis"] == "none" else "warning")
    missing = []
    if a["choice"] != "yes":
        missing.append("Để người dùng chủ động chọn riêng từng mục đích trước khi xử lý.")
    if a["record"] != "yes":
        missing.append("Kiểm tra hoặc bổ sung nhật ký ghi người đồng ý, thời điểm và nội dung.")
    if missing:
        return outcome("Cần kiểm tra sự đồng ý", "Chưa xác nhận đủ lựa chọn tự nguyện và bằng chứng lưu.",
                       " ".join(missing), "alert" if "no" in (a["choice"], a["record"]) else "warning")
    return outcome("Đã khai báo có lưu đồng ý", "Cần kiểm chứng bản ghi thực tế và phạm vi sử dụng.",
                   "Đối chiếu một bản ghi mẫu với từng mục đích, phiên bản thông báo và trạng thái rút lại.", "neutral")


def exemption(a, finding):
    if a["processing"] == "yes":
        return outcome("Có dấu hiệu thuộc ngoại lệ của miễn trừ", "Đơn vị khai báo có cung cấp dịch vụ xử lý dữ liệu cá nhân.",
                       "Kiểm tra hợp đồng dịch vụ và nghĩa vụ theo Điều 21, 22 và khoản 2 Điều 33.")
    status = finding["trang_thai"]
    if status in ("MAT_MIEN_TRU", "KHONG_THUOC_DIEN_MIEN"):
        return outcome("Cần rà soát nghĩa vụ của đơn vị", finding["giai_thich"],
                       "Đối chiếu nghĩa vụ đánh giá tác động xử lý, cập nhật hồ sơ và bố trí nhân sự bảo vệ dữ liệu.")
    if status == "CON_MIEN_TRU" and a["processing"] == "no" and finding.get("evidence_scope") != "partial":
        return outcome("Có thể thuộc diện miễn hoặc lựa chọn áp dụng", "Loại hình, quy mô và dữ liệu đã quét phù hợp với điều kiện sơ bộ.",
                       "Kiểm tra thời hạn áp dụng và dữ liệu chưa quét. Kết quả này không tự miễn nghĩa vụ C1.", "neutral")
    return outcome("Chưa đủ thông tin về miễn trừ", "Cần đối chiếu loại hình, hoạt động, số người và nhóm dữ liệu thực tế.",
                   "Kiểm tra hồ sơ đơn vị, số người đã xử lý dữ liệu và các trường nhạy cảm chưa phân loại.")


def evaluate(findings, labels, case, raw, now):
    answers, log = validate(findings, raw, now)
    c3 = rules.evaluate_c3(case, labels)
    c3["evidence_scope"] = findings["C3"].get("evidence_scope")
    items = {"C1": transfer(answers, now), "C2": consent(answers, findings["C2"]), "C3": exemption(answers, c3)}
    for key, item in items.items():
        item["reference"] = REFERENCES[key]
    return dict(items=items, answers=log, date=now.isoformat())
