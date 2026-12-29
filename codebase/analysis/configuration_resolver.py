"""Resolve only referenced HTTP origins from repository defaults. No environment reads."""
import json
import re
from collections import defaultdict
from .parser import text, field
from .code_index import PRIVATE
from .file_inventory import test_file

URL = re.compile(r'^https?://[a-zA-Z0-9.-]+(?::\d+)?(?:/[^\s"?#]*)?$')
KEY = re.compile(r'(?i)(?:url|uri|endpoint|address|host|origin)$')
QUOTED = re.compile(r"""^["']([^'"]*)['"]$""")


def normalize(key):
    return re.sub(r'[^a-z0-9]', '', key.lower())


class Configuration:
    def __init__(self, files, methods):
        self.values = defaultdict(set)
        self.examples = defaultdict(set)
        self.referenced = False
        self.steps = []
        self.bases = defaultdict(list)
        for path, kind in methods.items():
            if kind != "config" or test_file(path) or len(files[path]) > 524288:
                continue
            self.target = self.examples if path.lower().endswith(".example") else self.values
            src = files[path]
            if path.lower().endswith(".json"):
                try:
                    stack = [("", json.loads(src))]
                except (ValueError, RecursionError):
                    continue
                while stack:
                    prefix, obj = stack.pop()
                    if not isinstance(obj, dict):
                        continue
                    for key, val in obj.items():
                        if key.startswith("_") or PRIVATE.search(key):
                            continue
                        name = prefix + key
                        if isinstance(val, dict):
                            stack.append((name, val))
                        else:
                            self.record(name, val)
            else:
                parents = []
                for line in src.splitlines():
                    match = re.fullmatch(r'(\s*)([\w.-]+)\s*[:=]\s*([^#]*)', line)
                    if not match:
                        continue
                    indent, name, value = match.groups()
                    while parents and parents[-1][0] >= len(indent):
                        parents.pop()
                    if not value.strip() and line.rstrip().endswith(":"):
                        parents.append((len(indent), name))
                        continue
                    self.record("".join(x[1] for x in parents) + name, value.strip().strip("\"'"))

    def record(self, key, value):
        if KEY.search(key) and not PRIVATE.search(key) and isinstance(value, str):
            self.target[normalize(key)].add(value if URL.fullmatch(value) or not value else None)

    def lookup(self, name):
        self.referenced = True
        values = self.values.get(normalize(name), self.examples.get(normalize(name), set()))
        return next(iter(values)) if len(values) == 1 else None

    def option(self, project, path, fn, expr):
        m = re.fullmatch(r'(?:this\.)?(\w+)\.([\w.]+)', expr)
        if m:
            typ = project.relations.type_of(path, fn, m[1])
            if typ and KEY.search(m[2]):
                return self.lookup(typ.removesuffix("Options") + m[2])
        return None

    def resolve(self, project, path, fn, node, depth=0):
        if not node or depth > 9:
            return ""
        expr = text(node).strip()
        if len(expr) > 1600:
            return ""
        quoted = QUOTED.fullmatch(expr)
        if quoted:
            return quoted[1]
        env = re.fullmatch(r"""(?:(?:os\.getenv|os\.environ\.get|System\.getenv|Environment\.GetEnvironmentVariable|getenv|os\.Getenv|config\.get)\(\s*['"]([\w.:-]+)['"]\s*\)|(?:os\.environ|config|settings)\[['"]([\w.:-]+)['"]\]|(?:process\.env|import\.meta\.env|settings|config)\.([\w.]+))""", expr)
        option = self.option(project, path, fn, expr)
        if option is not None:
            return option
        if env:
            return self.lookup(next(v for v in env.groups() if v)) or ""
        if re.fullmatch(r'\$?\w+', expr):
            name = expr.lstrip("$")
            defs = project.local(path, fn, name, node.start_byte)
            if not defs:
                defs = project.relations.constants.get((path, name), ())
            if len(defs) == 1:
                stmt, value = defs[0]
                self.steps.append(stmt)
                return self.resolve(project, path, project.scope(stmt), value, depth+1)
        if node.type in ("binary_expression", "binary_operator", "binary_operation"):
            left = field(node, "left")
            right = field(node, "right")
            if left and right and node.text[left.end_byte-node.start_byte:right.start_byte-node.start_byte].strip() in (b"+", b"."):
                base = self.resolve(project, path, fn, left, depth+1)
                suffix = self.resolve(project, path, fn, right, depth+1)
                if URL.fullmatch(base) and suffix.startswith("/"):
                    return base.rstrip("/") + suffix
        if re.match(r'(?:new\s+)?(?:Uri|URI|URI.create|URL)\(', expr):
            args = field(node, "arguments")
            if args and args.named_child_count:
                return self.resolve(project, path, fn, args.named_children[0], depth+1)
        if node.type == "argument" and node.named_child_count == 1:
            return self.resolve(project, path, fn, node.named_children[0], depth+1)
        # Resolve empty-option fallback only when the checked name actually comes from that option.
        cond = re.fullmatch(r'string\.IsNullOrEmpty\((\w+)\)\s*\?\s*(?:\w+|"https?://[^"]+")\s*:\s*\$"\{\1\}/[^"]*"', expr)
        if cond:
            defs = project.local(path, fn, cond[1], node.start_byte)
            if len(defs) == 1:
                origin = re.fullmatch(r"""\((\w+\.[\w.]+)\s*\?\?\s*string.Empty\)\.TrimEnd\('/'\)""", text(defs[0][1]))
                if origin:
                    value = self.option(project, path, fn, origin[1])
                    if value is not None:
                        return value or self.resolve(project, path, fn, field(node, "consequence"), depth+1)
        return ""

    def address(self, project, path, fn, value, receiver):
        self.referenced = False
        self.steps = []
        url = self.resolve(project, path, fn, value)
        if url.startswith("/") and not url.startswith("//"):
            bases = self.bases.get((path, receiver), ())
            if len(bases) == 1:
                self.steps.append(bases[0][1])
                base = self.resolve(project, path, *bases[0])
                if URL.fullmatch(base):
                    return base.rstrip("/") + url, True
                return "", True
            if bases:
                return "", True
        return url, self.referenced
