"""Lexical definitions, module imports and call edges, keyed by syntax nodes."""
from collections import defaultdict
import posixpath
from .parser import field, text, walk, parse, GRAMMARS

FUNCTIONS = {"function_declaration", "function_expression", "arrow_function", "method_definition"}


def ancestor(n, types):
    n = n.parent
    while n and n.type not in types:
        n = n.parent
    return n


def scope(n):
    return ancestor(n, FUNCTIONS | {"program", "statement_block"})


def names(n):
    if not n:
        return
    if n.type in ("identifier", "shorthand_property_identifier_pattern"):
        yield text(n), ""
    elif n.type == "object_pattern":
        for c in n.named_children:
            if c.type == "pair_pattern":
                yield text(field(c, "value")), text(field(c, "key"))
            elif c.type == "shorthand_property_identifier_pattern":
                yield text(c), text(c)
    elif n.type == "array_pattern":
        for i, c in enumerate(n.named_children):
            yield text(c), str(i)


class Index:
    def __init__(self, files):
        self.trees, self.paths, self.imports, self.defaults = {}, {}, {}, {}
        self.defs, self.params, self.returns = defaultdict(list), {}, defaultdict(list)
        self.calls, self.targets, self.callers = [], {}, defaultdict(list)
        self.objects, self.functions, self.jsx_events = [], [], []
        self.assignments = defaultdict(list)
        self.form_writes = defaultdict(list)
        self.namespaces, self.exports = {}, {}
        for path, source in files.items():
            tree = parse(path, source)
            # A truncated source can yield an ERROR root. Its nodes have no
            # program scope, so leave this file to the hybrid fallback.
            if tree is not None and tree.root_node.type == "program":
                self.trees[path] = tree
                self.paths[tree.root_node] = path
        for path, tree in self.trees.items():
            for n in walk(tree.root_node):
                self.record(path, n)
        for call in self.calls:
            callee = field(call, "function")
            if callee and callee.type == "identifier" and ancestor(call, {"jsx_attribute"}):
                self.form_writes[self.path(call), text(callee)].append(call)
            fn = self.resolve(call, text(callee))
            if fn and fn.type in FUNCTIONS:
                self.targets[call] = fn
                self.callers[fn].append(call)

    def path(self, n):
        return self.paths[n if n.type == "program" else ancestor(n, {"program"})]

    def module(self, path, spec):
        if not spec.startswith((".", "@/")):
            return None
        base = posixpath.normpath(posixpath.join(posixpath.dirname(path), spec)) if spec.startswith(".") else spec[2:]
        bases = [base, "src/" + base] if spec.startswith("@/") else [base]
        for root in bases:
            for suffix in [""] + ["." + e for e in GRAMMARS] + ["/index." + e for e in GRAMMARS]:
                if root + suffix in self.trees:
                    return root + suffix

    def record(self, path, n):
        if n.type == "jsx_attribute" and len(n.named_children) == 2:
            key, expr = n.named_children
            if text(key).startswith("on") and text(key)[2:3].isupper() and expr.type == "jsx_expression":
                self.jsx_events.extend(c for c in expr.named_children if c.type != "comment")
        elif n.type == "import_statement":
            module = self.module(path, text(field(n, "source")).strip("'\""))
            if module:
                for spec in walk(n):
                    if spec.type == "import_specifier":
                        name = text(field(spec, "name"))
                        self.imports[path, text(field(spec, "alias")) or name] = module, name
                    elif spec.type == "namespace_import":
                        self.namespaces[path, text(spec.named_children[-1])] = module
                    elif spec.type == "identifier" and spec.parent.type == "import_clause":
                        self.imports[path, text(spec)] = module, "default"
        elif n.type == "export_statement" and any(c.type == "default" for c in n.children):
            self.defaults[path] = field(n, "declaration") or field(n, "value")
        elif n.type == "export_statement" and field(n, "source"):
            module = self.module(path, text(field(n, "source"))[1:-1])
            if module:
                for spec in walk(n):
                    if spec.type == "export_specifier":
                        key = text(field(spec, "name"))
                        self.exports[path, text(field(spec, "alias")) or key] = module, key
        elif n.type in FUNCTIONS:
            self.functions.append(n)
            if n.type == "function_declaration":
                self.defs[scope(n), text(field(n, "name"))].append((n, n, ""))
            params = field(n, "parameters")
            for i, arg in enumerate(params.named_children if params else [field(n, "parameter")]):
                for key, prop in names(field(arg, "pattern") or arg):
                    self.params[n, key] = (i, prop)
            body = field(n, "body")
            if body and body.type != "statement_block":
                self.returns[n].append(body)
        elif n.type in ("variable_declarator", "assignment_expression"):
            key = field(n, "name") or field(n, "left")
            val = field(n, "value") or field(n, "right")
            for name, prop in names(key):
                self.defs[scope(n), name].append((n, val, prop))
                if n.type == "assignment_expression" and not prop:
                    self.assignments[ancestor(n, FUNCTIONS | {"program"}), name].append((n, val))
        elif n.type == "return_statement" and n.named_children:
            self.returns[ancestor(n, FUNCTIONS)].append(n.named_children[0])
        elif n.type == "call_expression":
            self.calls.append(n)
        elif n.type == "object":
            self.objects.append(n)

    def branch_values(self, node, name, value):
        """Include writes through conditional blocks, respecting locally shadowed names."""
        owner = ancestor(node, FUNCTIONS | {"program"})
        for loc, expr in self.assignments.get((owner, name), ()):
            if not value.end_byte <= loc.start_byte < node.start_byte or scope(loc) == scope(value):
                continue
            block = scope(loc)
            while block and block != scope(value):
                if any(d.type == "variable_declarator" for d, _, _ in self.defs.get((block, name), ())):
                    break
                block = scope(block)
            if block and block == scope(value):
                yield expr

    def lookup(self, n, name):
        s = scope(n)
        while s:
            defs = self.defs.get((s, name), ())
            for loc, val, prop in reversed(defs):
                if loc.start_byte < n.start_byte or loc.type == "function_declaration":
                    if prop and val:
                        expr = val.named_children[-1] if val.type == "await_expression" else val
                        if expr.type == "call_expression" and text(field(expr, "function")) in ("require", "import"):
                            from .parser import args
                            inputs = args(expr)
                            if inputs and inputs[0].type == "string":
                                module = self.module(self.path(n), text(inputs[0])[1:-1])
                                if module:
                                    return self.exported(module, prop)
                    return val, prop, None
            if (s, name) in self.params:
                i, prop = self.params[s, name]
                return None, prop, (s, i)
            # A later reassignment in a loop does not declare a new local.
            if any(loc.type == "variable_declarator" for loc, _, _ in defs):
                return None, "", None
            s = scope(s)
        imported = self.imports.get((self.path(n), name))
        return self.exported(*imported) if imported else (None, "", None)

    def exported(self, path, key):
        seen = set()
        while (path, key) in self.exports:
            if (path, key) in seen:
                return None, "", None
            seen.add((path, key))
            path, key = self.exports[path, key]
        if key == "default":
            node = self.defaults.get(path)
            if node and node.type != "identifier":
                return node, "", None
            key = text(node)
        defs = self.defs.get((self.trees[path].root_node, key))
        if defs:
            return defs[-1][1], defs[-1][2], None
        return None, "", None

    def resolve(self, n, name):
        if name.startswith("this.") and name.count(".") == 1:
            body = ancestor(n, {"class_body"})
            if body:
                candidates = [m for m in body.named_children if m.type == "method_definition"
                              and text(field(m, "name")) == name[5:]]
                if len(candidates) == 1:
                    return candidates[0]
        if name.count(".") == 1:
            obj, key = name.split(".")
            module = self.namespaces.get((self.path(n), obj))
            if module and self.lookup(n, obj) == (None, "", None):
                return self.exported(module, key)[0]
        if "." not in name:
            value = self.lookup(n, name)[0]
            for _ in range(5):
                if not value or value.type != "identifier":
                    break
                value = self.lookup(value, text(value))[0]
            return value
