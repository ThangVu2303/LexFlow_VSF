"""Per-invocation backward slice from outbound arguments to contributing sources."""
import re
from . import limit
from .parser import args, field, text
from .symbols import FUNCTIONS


REVIEW = re.compile(r"mask|redact|anonym|aggregate|encrypt|hash|digest|sanitize|obfuscat", re.I)
SAFE = {"stringify", "join", "concat", "toString", "trim", "slice", "map", "filter",
        "from", "btoa", "encodeURIComponent", "String", "base64", "toLowerCase"}


class Slice:
    def __init__(self, index, graph, recipient=False):
        self.recipient = recipient
        self.graph = graph
        self.request_fields = set()
        self.interpolated = set()
        self.recipient_fields = set()
        self.index = index
        self.steps, self.fields, self.flags = [], set(), set()
        self.depth = limit("DATA_FLOW_MAX_DEPTH", 24, 48)
        self.cap = limit("DATA_FLOW_MAX_PATHS", 50, 250)
        self.remaining = self.cap * 16
        self.visited = set()
        self.excerpts = {}

    def project(self, value, env, depth):
        branch = Slice(self.index, self.graph, recipient=True)
        branch.trace(value, env, depth + 1)
        self.request_fields.update(branch.request_fields)
        if branch.flags.intersection({"transformation", "cycle", "dynamic_key"}):
            return set()
        return branch.request_fields | (branch.fields if not branch.flags else set())

    def step(self, n, operation):
        path = self.index.path(n)
        row, col = n.start_point
        loc = {"file": path, "line": row + 1, "column_byte": col + 1, "operation": operation}
        if loc not in self.steps:
            self.steps.append(loc)
            # Restrict single-line evidence to its own statement, even in minified code.
            stmt = n
            while stmt.parent and stmt.parent.type not in ("program", "statement_block", "arguments", "formal_parameters"):
                if stmt.type in FUNCTIONS or stmt.parent.start_point.row != row:
                    break
                stmt = stmt.parent
            if stmt.type not in FUNCTIONS and stmt.start_point.row == stmt.end_point.row:
                self.excerpts[id(loc)] = text(stmt)

    def trace(self, n, env, depth=0, prop=""):
        if not n:
            return
        self.remaining -= 1
        if depth > self.depth or self.remaining < 0 or len(self.steps) >= self.cap:
            self.flags.add("limit")
            return
        key = (n, prop, tuple(env.items()))
        if key in self.visited:
            return
        self.visited.add(key)
        kind = n.type
        if kind in ("comment", "property_identifier", "string_fragment", "number", "true", "false", "null"):
            return
        if kind in ("identifier", "shorthand_property_identifier"):
            name = text(n)
            val, destruct, param = self.index.lookup(n, name)
            projection = ".".join(filter(None, (destruct, prop)))
            if destruct == "data" and prop:
                projection = prop
            if kind == "shorthand_property_identifier" and name == "to" and not self.recipient:
                self.recipient_fields.update(self.project(n, env, depth))
            if val:
                for branch in self.index.branch_values(n, name, val):
                    self.step(branch, "branch")
                    self.trace(branch, env, depth + 1, projection)
                self.step(val, "assignment")
                self.trace(val, env, depth + 1, projection)
            elif param:
                fn, pos = param
                callers = [env[fn]] if env.get(fn) else []
                if not callers:
                    parent = fn.parent.parent if fn.parent and fn.parent.type == "arguments" else None
                    if not parent and len(self.graph.callbacks[fn]) == 1:
                        parent = self.graph.callbacks[fn][0]
                    method = field(parent, "function")
                    if method and text(field(method, "property")) in ("map", "flatMap", "forEach", "filter") and pos == 0:
                        self.step(parent, "callback_input")
                        self.trace(field(method, "object"), env, depth + 1, projection)
                    elif method and pos == 1 and text(field(method, "property")) == "map":
                        return
                    else:
                        self.fields.add(projection.rsplit(".", 1)[-1] or name)
                        self.flags.add("parameter")
                for caller in callers[:self.cap]:
                    inputs = args(caller)
                    if pos < len(inputs):
                        self.step(caller, "argument")
                        self.step(inputs[pos], "binding")
                        self.trace(inputs[pos], {**env, fn: caller}, depth + 1, projection)
                    else:
                        self.flags.add("parameter")
                if len(callers) > self.cap:
                    self.flags.add("limit")
            else:
                self.fields.add(prop.rsplit(".", 1)[-1] or name)
                self.step(n, "source")
            return
        if kind in ("member_expression", "subscript_expression"):
            base = field(n, "object")
            attr = field(n, "property") or field(n, "index")
            if text(n).startswith(("process.env.", "import.meta.env.")):
                return
            if kind == "subscript_expression" and attr.type == "identifier":
                key_node = self.index.resolve(attr, text(attr))
                if key_node and key_node.type == "string":
                    attr = key_node
            if kind == "subscript_expression" and attr.type not in ("string", "number"):
                self.flags.add("dynamic_key")
                return
            self.step(n, "property")
            key = text(attr).strip("'\"")
            self.trace(base, env, depth + 1, ".".join(filter(None, (key, prop))))
            return
        if kind == "pair":
            value = field(n, "value")
            key_name = text(field(n, "key")).strip("'\"")
            if key_name in ("body", "messages", "system", "content", "to", "data"):
                self.step(n, "outbound_field")
            if not self.recipient and key_name == "to":
                self.recipient_fields.update(self.project(value, env, depth))
            self.trace(value, env, depth)
            return
        if kind in ("object", "array") and prop:
            head, _, tail = prop.partition(".")
            for i, item in enumerate(n.named_children):
                name = str(i) if kind == "array" else text(field(item, "key") or item).strip("'\"")
                if item.type == "spread_element":
                    self.trace(item, env, depth, prop)
                elif name == head or (kind == "array" and not head.isdigit()):
                    self.trace(field(item, "value") or item, env, depth,
                               prop if kind == "array" and not head.isdigit() else tail)
            return
        if kind == "call_expression":
            callee = field(n, "function")
            name = text(callee).split(".")[-1]
            inputs = args(n)
            self.step(n, name[:60] if re.fullmatch(r"[\w$]+", name) else "call")
            if n in self.index.targets:
                fn = self.index.targets[n]
                if fn in env:
                    self.flags.add("cycle")
                    return
                for value in self.index.returns[fn]:
                    self.trace(value, {**env, fn: n}, depth + 1, prop)
                return
            if REVIEW.search(name) or name in ("count", "reduce"):
                self.flags.add("transformation")
            if name in ("single", "maybeSingle", "eq", "neq", "order", "limit", "range", "in", "match"):
                self.trace(field(callee, "object"), env, depth, prop)
                return
            if name == "get" and inputs and inputs[0].type == "string":
                receiver = field(callee, "object")
                if receiver and receiver.type == "identifier":
                    source = self.index.resolve(receiver, text(receiver))
                    if source and re.search(r"\b(?:req|request)\.formData\(", text(source)):
                        self.request_fields.add(text(inputs[0])[1:-1])
            if name == "json" and prop and text(field(callee, "object")) in ("req", "request"):
                self.request_fields.add(prop.split(".")[0])
            if name in ("json", "get", "select", "findMany", "findUnique", "download", "arrayBuffer", "blob"):
                if prop:
                    self.fields.add(prop.rsplit(".", 1)[-1])
                elif name in ("get", "select") and inputs and inputs[0].type == "string":
                    self.fields.update(re.findall(r"\w+", text(inputs[0])))
                else:
                    self.flags.add("unknown_source")
                return
            if name in ("map", "flatMap") and inputs:
                callback = inputs[0]
                if callback.type == "identifier":
                    callback = self.index.resolve(callback, text(callback))
                if callback and callback.type in FUNCTIONS:
                    self.step(callback, "map_callback")
                    for ret in self.index.returns[callback]:
                        self.trace(ret, env, depth + 1, prop)
                    return
                self.flags.add("unknown_function")
            if name in ("filter", "find", "findLast"):
                self.trace(field(callee, "object"), env, depth, prop)
                return
            if name not in SAFE:
                self.flags.add("unknown_function")
            if name in ("join", "concat", "toString", "trim", "slice", "filter", "toLowerCase"):
                self.trace(field(callee, "object"), env, depth, prop)
            for arg in inputs:
                if arg.type in FUNCTIONS:
                    for ret in self.index.returns[arg]:
                        self.trace(ret, env, depth + 1)
                else:
                    self.trace(arg, env, depth)
            return
        if kind in ("as_expression", "type_assertion", "satisfies_expression", "non_null_expression"):
            self.trace(n.named_children[-1 if kind == "type_assertion" else 0], env, depth, prop)
            return
        if kind in ("string", "regex") or kind in FUNCTIONS:
            return
        if kind == "template_substitution":
            self.step(n, "interpolation")
            if n.named_children and n.named_children[0].type == "identifier":
                identifier = n.named_children[0]
                value, key, _ = self.index.lookup(identifier, text(identifier))
                if key and value and re.fullmatch(r"(?:await\s+)?(?:req|request)\.json\(\)", text(value)):
                    self.interpolated.add(key)
        if kind == "template_string":
            self.step(n, "template")
        if kind == "array" or kind == "object":
            self.step(n, "payload")
        for child in n.named_children:
            if self.remaining < 0:
                self.flags.add("limit")
                break
            self.trace(child, env, depth, prop)
