"""Parse each source once. No imports or JS code are executed."""
from functools import lru_cache
from pathlib import PurePosixPath
from tree_sitter import Language, Parser
import tree_sitter_javascript as js
import tree_sitter_typescript as ts
from . import limit

GRAMMARS = {"ts": ts.language_typescript, "mts": ts.language_typescript, "cts": ts.language_typescript, "tsx": ts.language_tsx,
            **dict.fromkeys(["js", "jsx", "mjs", "cjs"], js.language)}


@lru_cache(maxsize=6)
def language(ext):
    return Language(GRAMMARS[ext]())


def parse(path, text):
    ext = PurePosixPath(path).suffix[1:].lower()
    if ext not in GRAMMARS:
        return None
    data = text.encode("utf8")
    if len(data) > limit("AST_MAX_FILE_SIZE_KB", 500, 2048) * 1024:
        return None
    tree = Parser(language(ext)).parse(data)
    if ext == "jsx" and tree.root_node.has_error:
        alternate = Parser(language("tsx")).parse(data)
        if not alternate.root_node.has_error:
            return alternate
    return tree


def walk(node):
    stack = [node]
    while stack:
        n = stack.pop()
        if n.type != "comment":
            yield n
            stack.extend(reversed(n.named_children))


def text(n):
    return n.text.decode("utf8") if n else ""


def field(n, name):
    return n.child_by_field_name(name) if n else None


def args(n):
    group = field(n, "arguments")
    return [x for x in group.named_children if x.type != "comment"] if group else []
