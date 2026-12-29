"""Report what was actually parsed, separately from the number of loaded files."""
from collections import Counter, defaultdict
from .language_detector import LABELS
from .framework_detector import frameworks


def report(files, languages, methods):
    by_language = defaultdict(Counter)
    for path, language in languages.items():
        by_language[language][methods.get(path, "unsupported")] += 1
    skipped = dict(getattr(files, "skipped", {}))
    counts = Counter(methods.get(path, "unsupported") for path in languages)
    partial = [{"file": path[:250], "method": method} for path, method in methods.items()
               if method in ("unsupported", "error", "candidate", "regex", "budget")]
    gaps = sum(counts[k] for k in ("unsupported", "error", "candidate", "regex", "budget"))
    gaps += sum(skipped.get(k, 0) for k in ("large", "unreadable", "budget"))
    return dict(total=len(files) + sum(skipped.values()), loaded=len(files), skipped=skipped,
                skipped_examples=getattr(files, "examples", []), gaps=gaps, methods=dict(counts),
                frameworks=frameworks(files), partial_examples=partial[:20],
                languages=[dict(id=lang, name=LABELS.get(lang, lang.capitalize()), files=sum(group.values()),
                                methods=dict(group)) for lang, group in sorted(by_language.items())])


def warnings(summary):
    messages = []
    if summary.get("gaps"):
        messages.append(f"{summary['gaps']} tệp chưa phân tích được đầy đủ. Hãy kiểm tra phạm vi trước khi kết luận.")
    if summary.get("methods", {}).get("generic"):
        messages.append("Phân tích cú pháp tổng quát chỉ nhận diện một số mẫu gửi dữ liệu. "
                        "Kiểm tra thêm các hàm tự viết, ORM và cấu hình khi chạy.")
    if summary.get("loaded") and set(summary["methods"]) <= {"config", "schema"}:
        messages.append("Chỉ có cấu hình hoặc lược đồ. Chưa có mã thực thi để xác minh lời gọi mạng.")
    return messages
