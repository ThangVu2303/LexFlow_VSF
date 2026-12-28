"""Local JS/TS analysis. Use settings at scan time so evaluation can switch engines."""
import os


def enabled(key):
    return os.getenv(key, "true").lower() not in ("0", "false", "no", "off")


def limit(key, default, maximum):
    return min(maximum, max(1, int(os.getenv(key) or default)))


def mode():
    name = (os.getenv("LEXFLOW_ANALYZER") or "hybrid").lower()
    if name not in ("regex", "hybrid", "ast"):
        raise ValueError("LEXFLOW_ANALYZER must be regex, ast or hybrid")
    return name if enabled("AST_ENABLED") else "regex"
