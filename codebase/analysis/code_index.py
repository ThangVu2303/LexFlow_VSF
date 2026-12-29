"""Bounded retrieval of evidence. The model never gets the entire file."""
import bisect
import re
import scanner
from .ir import Step

URL = re.compile(r"https?://[A-Za-z0-9.-]+(?::\d+)?(?:/[^\s\"'<>]*)?", re.I)
NETWORK = re.compile(r"(?i)\b(?:send(?:async)?|transmit|post(?:async|asjsonasync)?|publish|http[_-]?(?:post|send|request)|request|upload|call\s+api)\b")
PRIVATE = re.compile(r"(?i)(?:password|authorization|api[_-]?key|private[_-]?key|bearer|access[_-]?token|secret|connectionstring|-----BEGIN)")


def safe(text):
    """Omit credential-bearing lines, query strings and inline e-mail addresses."""
    text = "\n".join("[REDACTED]" if PRIVATE.search(line) else scanner.redact(line)
                     for line in text.splitlines())
    text = re.sub(r"(https?://)[^/\s@]+@", r"\1[REDACTED]@", text)
    text = re.sub(r"(https?://[^?\s'\"]+)\?[^'\"\s]*", r"\1?[REDACTED]", text)
    return re.sub(r"[\w.+-]+@[\w.-]+\.\w+", "[REDACTED]", text)


def identifiers_only(line):
    """For unknown syntax, avoid forwarding quoted data or values in URLs."""
    line = re.sub(r"""(['"`])(?:\\.|(?!\1).)*\1""", "[LITERAL]", line)
    return re.sub(r"https?://\S+|\b\d{5,}\b", "[LITERAL]", line)


class CodeIndex:
    def __init__(self, path, text):
        self.path = path
        self.raw = text.encode("utf8")
        self.starts = [0] + [m.end() for m in re.finditer(b"\n", self.raw)]

    def step(self, start, end, operation):
        line = bisect.bisect_right(self.starts, start)
        snippet = safe(self.raw[start:end].decode("utf8").strip())[:500]
        return Step(self.path, line, start, end, operation, snippet)

    def at(self, node, operation):
        return self.step(node.start_byte, node.end_byte, operation)

    def window(self, line):
        rows = []
        for i in range(max(0, line - 5), min(len(self.starts), line + 2)):
            end = self.starts[i+1] if i+1 < len(self.starts) else len(self.raw)
            if end - self.starts[i] > 500:
                continue
            step = self.step(self.starts[i], end, "candidate")
            if step.text and not step.text.startswith(("#", "//", "--", "*", "/*", "[REDACTED]")):
                rows.append(step)
        return rows
