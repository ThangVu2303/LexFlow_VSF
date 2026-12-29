"""Per-invocation backward slice from outbound arguments to contributing sources."""
import re
from . import limit
from .parser import args, field, text
from .symbols import FUNCTIONS, ancestor, scope


REVIEW = re.compile(r"mask|redact|anonym|aggregate|encrypt|hash|digest|sanitize|obfuscat", re.I)
SAFE = {"stringify", "join", "concat", "toString", "trim", "slice", "map", "filter",
        "from", "btoa", "encodeURIComponent", "String", "base64", "toLowerCase"}


# Only known, literal substitutions preserve provenance. Arbitrary regexes can
# remove an identifier entirely, and replacement functions can add new fields.
ESCAPES = {
    "&": {"&amp;"}, "<": {"&lt;"}, ">": {"&gt;"}, '"': {"&quot;"},
    "'": {"&#39;", "&#x27;", "&apos;"}, r"\+": {"-"}, r"\/": {"_"},
    "=+$": {""},
}


def encoding_replace(inputs):
    if len(inputs) != 2 or inputs[1].type != "string":
        return False
    pattern = text(inputs[0])
    if inputs[0].type == "regex" and pattern.endswith(("/g", "/")):
        key = pattern[1:-2] if pattern.endswith("/g") else pattern[1:-1]
    elif inputs[0].type == "string" and pattern[1:-1] in "&<>\"'":
        key = pattern[1:-1]
    else:
        return False
    return text(inputs[1])[1:-1] in ESCAPES.get(key, ())


def string_concat(n):
    """Only split + expressions where a string literal establishes concatenation."""
    while n and n.type == "binary_expression" and text(field(n, "operator")) == "+":
        right = field(n, "right")
        if right and right.type in ("template_string", "string"):
            return True
        n = field(n, "left")
    return bool(n and n.type in ("template_string", "string"))


class Slice:
    def __init__(self, index, graph, recipient=False, notification=False):
        self.notification = notification
        self.recipient = recipient
        self.graph = graph
        self.request_fields = set()
        self.interpolated = set()
        self.recipient_fields = set()
        self.db_fields = set()
        self.payload_proofs = []
        self.parts = []
        self.control_flags = set()
        self.projected = set()
        self.indirect = False
        self.payload_interpolated = set()
        self.subject_fields = set()
        self.subject_proofs = set()
        self.form_input = False
        self.recording = False
        self.media = False
        self.download_depth = 0
        self.message_parts = {}
        self.branch_count = 0
        self.gaps = set()
        self.index = index
        self.steps, self.fields, self.flags = [], set(), set()
        # A longer wrapper chain or notification uses additional local work,
        # within explicit operator limits. The model context cap stays unchanged.
        self.depth = limit("DATA_FLOW_MAX_DEPTH", 24, 48)
        self.cap = limit("DATA_FLOW_MAX_PATHS", 50, 250)
        self.remaining = self.cap * 16
        self.visited = set()
        self.excerpts = {}

    def service_config(self, node, depth=0):
        """Require a service-account environment source, never just a field name."""
        if not node or depth > 8:
            return False
        if node.type == "identifier":
            value, prop, param = self.index.lookup(node, text(node))
            return (not prop and not param and value and value.parent.type == "variable_declarator"
                    and text(value.parent.parent).startswith("const ")
                    and self.service_config(value, depth + 1))
        if node.type in ("parenthesized_expression", "as_expression", "non_null_expression"):
            return self.service_config(node.named_children[0], depth + 1)
        if node.type == "call_expression" and not args(node):
            method = field(node, "function")
            if text(field(method, "property")) == "trim":
                return self.service_config(field(method, "object"), depth + 1)
        if (node.type == "binary_expression" and text(field(node, "operator")) in ("||", "??")
                and text(field(node, "right")) in ("''", '""')):
            return self.service_config(field(node, "left"), depth + 1)
        return re.fullmatch(r"(?:process|import\.meta)\.env\.(?:[A-Z0-9]+_)*(?:SERVICE_ACCOUNT|SA_JSON|SA_KEY)(?:_JSON)?",
                            text(node)) is not None

    def key_literal(self, node, env, depth=0):
        """Resolve only immutable keys or the actual argument of this invocation."""
        if not node or depth > 8:
            return None
        if node.type in ("string", "number"):
            return text(node).strip("'\"")
        if node.type == "template_string" and all(c.type == "string_fragment" for c in node.named_children):
            return text(node)[1:-1]
        if node.type == "binary_expression" and text(field(node, "operator")) == "+":
            left, right = field(node, "left"), field(node, "right")
            if left.type == right.type == "string":
                return self.key_literal(left, env, depth+1) + self.key_literal(right, env, depth+1)
        if node.type != "identifier":
            return None
        val, prop, param = self.index.lookup(node, text(node))
        if prop:
            return None
        if param and env.get(param[0]):
            values = args(env[param[0]])
            if param[1] < len(values):
                return self.key_literal(values[param[1]], env, depth+1)
        if val and val.parent and val.parent.type == "variable_declarator" and text(val.parent.parent).startswith("const "):
            return self.key_literal(val, env, depth+1)
        return None

    def payload_parts(self, value, env, key):
        """Split concatenated values, never split across a masking function."""
        if self.recipient or not value or len(self.parts) >= 12:
            return
        # Resolve direct aliases before splitting. Keep branches and
        # destructured assignments together for the regular slice.
        for _ in range(6):
            if value.type not in ("identifier", "shorthand_property_identifier"):
                break
            target, prop, _ = self.index.lookup(value, text(value))
            if not target or prop or any(self.index.branch_values(value, text(value), target)):
                break
            value = target
        items = [value]
        if value.type == "binary_expression" and string_concat(value):
            while len(items) < 12 and items[0].type == "binary_expression" and string_concat(items[0]):
                node = items.pop(0)
                items[:0] = [field(node, "left"), field(node, "right")]
        elif value.type == "template_string":
            items = [part for part in value.named_children if part.type == "template_substitution"]
        elif value.type == "call_expression":
            fn = field(value, "function")
            receiver = field(fn, "object")
            if (text(field(fn, "property")) == "join" and receiver and receiver.type == "array"
                    and all(arg.type == "string" for arg in args(value))):
                items = receiver.named_children
        elif value.type == "array":
            items = value.named_children
        for item in items[:12-len(self.parts)]:
            if not item or item.type in ("string", "number", "comment"):
                continue
            part = Slice(self.index, self.graph, recipient=True)
            part.trace(item, env)
            self.gaps.update(part.flags)
            self.parts.append(dict(key=key, fields=sorted(part.fields), projected=sorted(part.projected),
                                   flags=sorted(part.flags), form=part.form_input,
                                   indirect=part.indirect, request=bool(part.request_fields)))

    def payload_branch(self, value, env):
        # Resolve content independently of e.g. a dynamic model selector or HTTP header.
        self.branch_count += 1
        branch = Slice(self.index, self.graph, recipient=True)
        branch.trace(value, env)
        # Unrelated user prompt parameters do not invalidate an independently
        # projected amount, provided no operation could alter the payload.
        if branch.flags <= {"parameter"}:
            self.subject_proofs.update(branch.subject_fields)
        if not branch.flags:
            self.payload_interpolated.update(branch.interpolated)
        if not branch.flags and branch.db_fields:
            self.payload_proofs.append((branch.db_fields, branch.steps))
        self.gaps.update(branch.flags)

    def project(self, value, env, depth):
        branch = Slice(self.index, self.graph, recipient=True)
        branch.trace(value, env, depth + 1)
        self.request_fields.update(branch.request_fields)
        if branch.flags.intersection({"transformation", "cycle", "dynamic_key"}):
            return set()
        # A named address on a bound caller or a projected customer is distinct
        # from a wrapper parameter whose origin is still unknown.
        if branch.flags == {"parameter"} and any(
                x["operation"] in ("binding", "property") for x in branch.steps):
            return branch.request_fields | (branch.fields & {"email", "emailAddress", "mail"})
        return branch.request_fields | (branch.fields if not branch.flags else set())

    def user_input(self, call):
        """Link the second useState binding to an actual form value write."""
        decl = call.parent
        pattern = field(decl, "name")
        if not pattern or pattern.type != "array_pattern" or len(pattern.named_children) != 2:
            return False
        setter = text(pattern.named_children[1])
        for write in self.index.form_writes[self.index.path(call), setter]:
            if (ancestor(write, FUNCTIONS) in self.index.jsx_events
                    and self.index.lookup(write, setter)[0] == call and args(write)
                    and re.fullmatch(r"[\w$]+\.(?:currentTarget|target)\.value", text(args(write)[0]))):
                self.step(write, "form_input")
                return True
        return False

    def scoped_projection(self, call, prop):
        """Follow db.select().from(table).where(eq(table.userId,...)).
        Predicate columns identify the subject but are not part of the payload.
        """
        source = field(field(call, "function"), "object")
        select = field(field(source, "function"), "object")
        if (text(field(field(source, "function"), "property")) != "from"
                or text(field(field(select, "function"), "property")) != "select"
                or args(select) or not args(source) or not args(call)):
            return False
        table, test = text(args(source)[0]), args(call)[0]
        leaf = prop.rsplit(".", 1)[-1]
        if not leaf:
            self.flags.add("projection_unknown")
            return True
        self.step(source, "database")
        self.step(test, "projection")
        self.db_fields.add(leaf)
        self.fields.add(leaf)
        if (text(field(test, "function")) == "eq" and len(args(test)) == 2
                and text(args(test)[0]) in {table + "." + k for k in ("userId","user_id","customerId","customer_id")}
                and text(args(test)[1]) not in ("null", "undefined")
                and re.search(r"transaction|payment|bank_?account|ledger", table, re.I)
                and re.fullmatch(r"amount|balance|txnType|accountNumber|paymentMethod", leaf, re.I)):
            self.subject_fields.add(leaf)
        return True

    def step(self, n, operation):
        path = self.index.path(n)
        row, col = n.start_point
        # Keep the byte range of the operation and the enclosing excerpt separate.
        stmt = n
        while stmt.parent and stmt.parent.type not in (
                "program", "statement_block", "arguments", "formal_parameters",
                "if_statement", "for_statement", "for_in_statement"):
            if stmt.type in FUNCTIONS or stmt.parent.type in FUNCTIONS:
                break
            if stmt.parent.type == "variable_declarator" and stmt.parent.parent.named_child_count > 1:
                stmt = stmt.parent
                break
            if stmt.parent.start_point.row != row and stmt.parent.type != "variable_declarator":
                break
            stmt = stmt.parent
        start, end = stmt.start_byte, stmt.end_byte
        body = field(stmt, "body")
        if body and (stmt.type in FUNCTIONS or stmt.type == "for_in_statement"):
            end = body.start_byte
        loc = {"file": path, "line": stmt.start_point.row + 1, "column_byte": col + 1,
               "operation": operation, "start_byte": start, "end_byte": end,
               "node_start": n.start_byte, "node_end": n.end_byte}
        if loc not in self.steps:
            self.steps.append(loc)
            self.excerpts[id(loc)] = stmt.text[:end-start].decode("utf8")

    def trace(self, n, env, depth=0, prop=""):
        if not n:
            return
        if depth == 0 and not self.visited and (len(env) >= 2 or self.notification or (self.recipient and env)):
            self.depth = limit("DATA_FLOW_MAX_DEPTH", 32, 48)
            self.cap = limit("DATA_FLOW_MAX_PATHS", 90, 250)
            self.remaining = self.cap * 16
        self.remaining -= 1
        if depth > self.depth or self.remaining < 0 or len(self.steps) >= self.cap:
            self.flags.add("limit")
            return
        key = (n, prop, tuple(env.items()))
        if key in self.visited:
            return
        self.visited.add(key)
        kind = n.type
        if kind == "binary_expression" and string_concat(n):
            self.step(n, "concat")
        elif kind in ("ternary_expression", "binary_expression", "if_statement", "spread_element",
                      "unary_expression", "sequence_expression", "update_expression"):
            self.indirect = True
        if kind in ("comment", "property_identifier", "string_fragment", "number", "true", "false", "null"):
            return
        if kind in ("identifier", "shorthand_property_identifier"):
            name = text(n)
            if kind == "shorthand_property_identifier" and name in (
                    "body", "messages", "system", "content", "prompt", "input", "contents", "data", "metadata"):
                self.payload_parts(n, env, name)
                self.step(n, "outbound_field")
            val, destruct, param = self.index.lookup(n, name)
            projection = ".".join(filter(None, (destruct, prop)))
            if destruct == "data" and prop:
                projection = prop
            if kind == "shorthand_property_identifier" and name == "to" and not self.recipient:
                self.recipient_fields.update(self.project(n, env, depth))
            if not val and not param:
                # A local declared without an initializer may be assigned in a try block.
                owner = ancestor(n, FUNCTIONS | {"program"})
                writes = self.index.assignments.get((owner, name), ())
                if projection == "client_email" and len(writes) == 1:
                    loc, expr = writes[0]
                    block = scope(loc)
                    if (loc.end_byte < n.start_byte and block.parent and block.parent.type == "try_statement"
                            and not any(d.type == "variable_declarator" for d, _, _ in self.index.defs.get((block, name), ()))
                            and scope(block) == scope(n) and text(field(expr, "function")) == "JSON.parse"
                            and len(args(expr)) == 1 and self.service_config(args(expr)[0])
                            and any(d.type == "variable_declarator" and not value and d.start_byte < loc.start_byte
                                    for d, value, _ in self.index.defs.get((scope(n), name), ()))):
                        self.step(expr, "service_identity")
                        self.trace(args(expr)[0], env, depth + 1)
                        return
                loop = ancestor(n, {"for_in_statement"} | FUNCTIONS)
                if (loop and loop.type == "for_in_statement" and text(field(loop, "left")) == name
                        and text(field(loop, "operator")) == "of"):
                    self.step(loop, "iteration")
                    self.trace(field(loop, "right"), env, depth + 1, projection)
                    return
            if val:
                for branch in self.index.branch_values(n, name, val):
                    self.indirect = True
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
                        self.step(n, "parameter_source")
                        if projection and name not in ("req", "request", "body", "input", "form"):
                            self.projected.add(projection.rsplit(".", 1)[-1])
                        self.fields.add(projection.rsplit(".", 1)[-1] or name)
                        self.flags.add("parameter")
                for caller in callers[:self.cap]:
                    inputs = args(caller)
                    if pos < len(inputs):
                        self.step(caller, "argument")
                        self.step(fn, "parameter_definition")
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
            key = text(attr)
            if kind == "subscript_expression":
                key = self.key_literal(attr, env)
                if key is None:
                    self.flags.add("dynamic_key")
                    self.step(n, "unresolved_key")
                    return
                self.step(attr, "resolved_key")
            if key in {"latitude", "longitude", "lat", "lng"} and re.search(
                    r"(?:^|\.)(?:coords|currentUser|user|profile|device|geolocation)$", text(base)):
                self.step(n, "subject_location")
            self.step(n, "property")
            self.trace(base, env, depth + 1, ".".join(filter(None, (key, prop))))
            return
        if kind == "object" and self.notification and not prop:
            # Trace siblings before a long message can exhaust the main budget.
            for item in n.named_children:
                if item.type not in ("pair", "shorthand_property_identifier"):
                    continue
                key_name = text(field(item, "key") or item).strip("'\"")
                if key_name not in ("chat_id", "text", "caption") or key_name in self.message_parts:
                    continue
                part = Slice(self.index, self.graph, recipient=True)
                part.trace(field(item, "value") or item, env)
                self.message_parts[key_name] = {
                    "fields": sorted(part.fields), "flags": sorted(part.flags)}
                self.step(item, "message_part")
        if kind == "pair":
            value = field(n, "value")
            key_name = text(field(n, "key")).strip("'\"")
            # Keep SDK configuration separate from unresolved payload values.
            if (not self.recipient and key_name in ("model", "temperature", "max_tokens", "maxTokens")
                    and n.parent.parent and n.parent.parent.type == "arguments"):
                control = Slice(self.index, self.graph, recipient=True)
                control.trace(value, env)
                self.control_flags.update(control.flags)
            if key_name in ("body", "messages", "system", "content", "prompt", "input", "contents", "to", "data", "metadata"):
                if key_name != "to":
                    self.payload_parts(value, env, key_name)
                self.step(n, "outbound_field")
            if (not self.recipient and key_name in ("inlineData", "inline_data")
                    and value and value.type == "object" and self.branch_count < 6):
                self.branch_count += 1
                for part in value.named_children:
                    if text(field(part, "key")) == "data":
                        media = Slice(self.index, self.graph, recipient=True)
                        media.media = True
                        media.trace(field(part, "value"), env)
                        if media.recording and media.flags == {"download"}:
                            self.recording = True
                            for row in media.steps:
                                if row not in self.steps and len(self.steps) < self.cap:
                                    self.steps.append(row)
                                    if id(row) in media.excerpts:
                                        self.excerpts[id(row)] = media.excerpts[id(row)]
            if not self.recipient and key_name in ("messages", "content", "system", "prompt", "metadata") and self.branch_count < 6:
                self.payload_branch(value, env)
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
                if len(self.index.returns[fn]) != 1:
                    self.indirect = True
                for value in self.index.returns[fn]:
                    self.step(value, "return_value")
                    self.trace(value, {**env, fn: n}, depth + 1, prop)
                return
            if (text(callee) == "JSON.parse" and prop == "client_email"
                    and len(inputs) == 1 and self.service_config(inputs[0])):
                self.step(n, "service_identity")
                self.trace(inputs[0], env, depth + 1)
                return
            if text(callee) == "JSON.parse" and prop:
                self.fields.add(prop.rsplit(".", 1)[-1])
            if REVIEW.search(name) or name in ("count", "reduce"):
                self.flags.add("transformation")
            if name == "useState" and prop == "0" and self.user_input(n):
                self.form_input = True
                if inputs:
                    self.trace(inputs[0], env, depth + 1)
                return
            if name in ("getSession", "getServerSession", "useSession") and re.fullmatch(
                    r"(?:data\.)?(?:session\.)?(?:user\.(?:id|email)|userId|user_id)", prop):
                key = "email" if prop.endswith("email") else "user_id"
                self.step(n, "session_subject")
                self.subject_fields.add(key)
                self.fields.add(key)
                return
            if name == "catch" and len(inputs) == 1 and inputs[0].type in FUNCTIONS:
                fallback = self.index.returns[inputs[0]]
                if len(fallback) == 1 and fallback[0].type == "null":
                    self.trace(field(callee, "object"), env, depth + 1, prop)
                    return
            if name == "arrayBuffer" and not inputs:
                self.trace(field(callee, "object"), env, depth + 1, prop)
                return
            if name == "download" and inputs and text(callee).endswith(".download"):
                if self.media:
                    self.download_depth += 1
                    self.trace(inputs[0], env, depth + 1)
                    self.download_depth -= 1
                self.flags.add("download")
                return
            if name == "where" and self.scoped_projection(n, prop):
                return
            if text(callee) in ("Object.freeze", "Object.seal") and inputs:
                self.trace(inputs[0], env, depth+1, prop)
                return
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
            if name == "select" and inputs and inputs[0].type == "string":
                query = field(callee, "object")
                if query and query.type == "call_expression" and text(field(field(query, "function"), "property")) == "from":
                    self.step(query, "database")
                    self.step(inputs[0], "projection")
                    selected = {k.strip() for k in text(inputs[0])[1:-1].split(",") if re.fullmatch(r"\s*\w+\s*", k)}
                    leaf = prop.rsplit(".", 1)[-1]
                    if leaf in selected:
                        self.db_fields.add(leaf)
                        if self.download_depth and args(query) and args(query)[0].type == "string" and leaf in {"file_path", "audio_path", "recording_path"}:
                            table = text(args(query)[0]).strip("'\"")
                            if table in {"cuoc_goi", "call_recordings", "phone_calls", "voice_calls"}:
                                self.recording = True
                    elif leaf and leaf != "data":
                        self.flags.add("projection_unknown")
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
            if name in ("slice", "split", "substring", "replace", "replaceAll", "at") or (
                    name == "stringify" and len(inputs) > 1):
                self.indirect = True
            if name in ("filter", "find", "findLast", "sort", "reverse", "flat", "toSorted", "at", "toLocaleString"):
                self.trace(field(callee, "object"), env, depth, prop)
                return
            if name in ("split", "toUpperCase", "trimStart", "trimEnd", "substring", "replace", "replaceAll"):
                if name in ("replace", "replaceAll"):
                    if encoding_replace(inputs):
                        self.trace(field(callee, "object"), env, depth, prop)
                        return
                    self.flags.add("transformation")
                self.trace(field(callee, "object"), env, depth + 1, prop)
                for arg in inputs[1:]:
                    self.trace(arg, env, depth + 1)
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
