"""Verify locations locally; text equality alone never proves cross-file propagation."""
import re
from .code_index import NETWORK


def validate(flow, indexes):
    if not flow.steps or flow.steps[-1].operation != "send":
        return False
    for row in flow.steps:
        source = indexes.get(row.file)
        if not source or not 0 <= row.start_byte < row.end_byte <= len(source.raw):
            return False
        if source.step(row.start_byte, row.end_byte, row.operation) != row or not row.text:
            return False
    return True


def validate_proposal(proposal, rows, line):
    """A proposal must cite two known rows and the same unmodified value."""
    if not isinstance(proposal, dict):
        return []
    source, sink = proposal.get("source"), proposal.get("sink")
    if type(source) is not int or type(sink) is not int or sink != line or source >= sink:
        return []
    variable = proposal.get("variable")
    if not isinstance(variable, str) or not re.fullmatch(r"[A-Za-z_]\w{1,63}", variable):
        return []
    known = {row["line"]: row for row in rows}
    if source not in known or sink not in known:
        return []
    if (variable.upper() in {"LITERAL", "REDACTED", "INTO", "FROM", "USER", "TO", "READ"}
            or NETWORK.fullmatch(variable) or not NETWORK.search(known[sink]["text"])):
        return []
    token = re.compile(r"\b" + re.escape(variable) + r"\b")
    if not all(token.search(known[n]["text"]) for n in (source, sink)):
        return []
    if any("[REDACTED]" in known[n]["text"] or known[n]["file"] != known[sink]["file"]
           for n in (source, sink) if "file" in known[n] and "file" in known[sink]):
        return []
    if any(n not in known or token.search(known[n]["text"]) for n in range(source + 1, sink)):
        return []
    return [known[n] for n in sorted({source, sink})]
