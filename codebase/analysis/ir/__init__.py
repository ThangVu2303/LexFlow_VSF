"""One ordered data path per call. All ranges refer to the original UTF-8 bytes."""
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class Step:
    file: str
    line: int
    start_byte: int
    end_byte: int
    operation: str
    text: str


@dataclass
class Flow:
    language: str
    endpoint: str
    steps: list[Step]
    fields: list[str]
    gaps: list[str]

    def as_dict(self):
        return asdict(self)


def native_flow(sink, language):
    """Preserve V10's evidence and its ordering without re-parsing JS or TS."""
    ast = sink.get("ast", {})
    steps = [Step(row["file"], row["line"], row.get("start_byte"), row.get("end_byte"),
                  row["operation"], row["text"]) for row in ast.get("steps", [])]
    if not steps:
        steps = [Step(sink["file"], sink["line"], None, None, "send", sink.get("snippet", ""))]
    return Flow(language, sink.get("endpoint"), steps, ast.get("fields", []),
                ast.get("flags", []) if ast else ["regex"]).as_dict()
