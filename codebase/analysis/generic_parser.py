"""Bounded Tree-sitter adapter for supported call and binding shapes.

Keep syntax coverage separate from flow coverage. Configuration and bare
URLs never create a call. Unresolved origins stay open for review.
"""
from collections import defaultdict
from dataclasses import asdict
from functools import lru_cache
import re

import scanner
from . import cross_language, semantic_resolver as semantic, transformation
from .ir.relations import Relations
from .call_graph import callers, registration
from .data_flow import reaching_writes
from .configuration_resolver import Configuration
from .code_index import CodeIndex
from .evidence_validator import validate
from .ir import Flow
from .languages import csharp, outbound
from .parser import text, field, walk

CALLS = {"call", "invocation_expression", "call_expression", "method_invocation", "function_call",
         "scoped_call_expression", "member_call_expression", "function_call_expression", "method_call"}
FUNCTIONS = {"method_declaration", "function_definition", "function_declaration", "function_item",
             "method", "method_definition", "constructor_declaration", "local_function_statement", "arrow_function", "function_expression"}
ASSIGN = {"assignment", "assignment_expression", "variable_declarator", "short_var_declaration",
          "let_declaration", "assignment_statement", "property_declaration", "var_spec"}
IDENT = re.compile(r"^\$?[A-Za-z_]\w*$")
MEMBER = re.compile(r"""^\$?[\w]+(?:\??\.|->|::)(?:[\w]+(?:\??\.|->|::))*([\w]+)$""")

@lru_cache(maxsize=64)
def grammar(language):
    from tree_sitter_language_pack import get_language
    return get_language(language)


def owner(node):
    parent = node.parent
    while parent and parent.type not in FUNCTIONS:
        parent = parent.parent
    return parent


def parameters(fn):
    group = field(fn, "parameters")
    if not group:
        return []
    names = []
    for n in group.named_children:
        if n.type == "comment":
            continue
        name = field(n, "name") or field(n, "pattern")
        if not name and n.type == "typed_parameter" and n.named_children:
            name = n.named_children[0]
        names.append(text(name or n).strip().lstrip("$"))
    if fn.type == "function_definition" and names[:1] in (["self"], ["cls"]):
        return names[1:]
    return names


def unpack(node):
    while node and node.type in ("argument", "expression_list", "parenthesized_expression",
                                 "value_argument", "reference_expression", "await_expression") and node.named_child_count == 1:
        node = node.named_children[0]
    return node


def invocation(node):
    args = field(node, "arguments")
    if not args:
        args = next((n for n in node.named_children if n.type in ("arguments", "argument_list", "call_suffix")), None)
    if not args:
        return "", []
    callee = node.text[:args.start_byte - node.start_byte].decode().strip()
    callee = re.sub(r"<[\w., ?]+>$", "", callee)
    if args.type == "call_suffix" and args.named_children:
        args = args.named_children[0]
    return callee, [unpack(n) for n in args.named_children if "comment" not in n.type]


def assignment(node):
    name = field(node, "name") or field(node, "left") or field(node, "pattern")
    val = field(node, "value") or field(node, "right")
    if not val and node.type == "property_declaration" and node.named_child_count >= 3:
        if node.named_children[1].type == "variable_declaration":
            name, val = node.named_children[1], node.named_children[-1]
    if not val and node.type == "assignment" and node.named_child_count == 2:
        name, val = node.named_children
    if not val and node.type == "variable_declarator" and node.named_child_count >= 2:
        val = node.named_children[-1]
    if val and IDENT.fullmatch(text(name)):
        return text(name).lstrip("$"), unpack(val)


def literal(node):
    if not node:
        return ""
    expr = text(node).strip()
    match = re.fullmatch(r"""(?:URI(?:\.create)?|new Uri)?\(?\s*["']([^"'\s]+)["']\s*\)?""", expr)
    return match[1] if match else ""


class Project:
    def __init__(self, files=None, languages=None):
        from .language_detector import CONFIG
        self.config = Configuration(files or {}, {k: "config" for k,v in (languages or {}).items() if v in CONFIG})
        self.relations = Relations()
        self.connections = defaultdict(list)
        self.scope = owner
        self.indexes = {}
        self.definitions = defaultdict(list)
        self.calls = defaultdict(list)
        self.variables = defaultdict(list)
        self.outgoing = []
        self.routes = defaultdict(set)
        self.tables = set()
        self.entities = defaultdict(list)

    def add(self, path, code, lang, tree=None):
        from tree_sitter import Parser
        idx = CodeIndex(path, code)
        if tree is None:
            try:
                tree = Parser(grammar(lang)).parse(idx.raw)
            except (ImportError, LookupError, RuntimeError, ValueError, OSError, TypeError, AttributeError):
                return "unsupported"
        self.indexes[path] = idx
        root = tree.root_node
        if lang == "csharp":
            for name, props in csharp.entities(root).items():
                self.entities[name].append((path, props))
        for n in walk(root):
            if lang == "csharp" and n.type == "generic_name":
                dbset = re.fullmatch(r"DbSet\s*<\s*(\w+)\s*>", text(n))
                if dbset:
                    self.tables.add(dbset[1])
            if n.type == "class_declaration" and field(n, "interfaces"):
                for interface in walk(field(n, "interfaces")):
                    if interface.type == "type_identifier":
                        self.relations.register(lang, text(interface), text(field(n, "name")), path, interface)
            if n.type in FUNCTIONS:
                name = text(field(n, "name"))
                if name:
                    self.definitions[lang, name].append(n)
                route = cross_language.route(lang, n)
                if route:
                    self.routes[route].add((path, n.start_byte))
            if n.type in ("variable_declarator", "formal_parameter", "parameter", "parameter_declaration",
                          "typed_parameter", "property_declaration"):
                semantic.declaration(self, path, n, owner(n))
            if n.type in ASSIGN:
                pair = assignment(n)
                semantic.assignment(self, path, n, owner(n), pair)
                if pair:
                    self.variables[path, owner(n), pair[0]].append((n, pair[1]))
            if n.type not in CALLS or n.has_error or n.end_byte - n.start_byte > 16_384:
                continue
            if n.parent and n.parent.type in ("decorator", "attribute", "annotation"):
                continue
            callee, args = invocation(n)
            if n.type == "invocation_expression" or re.search(r"register|bind|provide", callee, re.I):
                registration(self.relations, lang, path, n)
            if not args:
                continue
            fn = owner(n)
            semantic.mutation(self, path, fn, n, callee, args)
            name = re.split(r"->|::|\.", callee)[-1]
            if IDENT.fullmatch(name):
                self.calls[lang, name].append((path, fn, n, args))
            call = outbound(lang, callee, args)
            if not call:
                continue
            method, url, payload = call
            if lang == "rust" and not payload and n.parent and n.parent.parent:
                builder = n.parent.parent
                if builder.type == "call_expression":
                    outer, values = invocation(builder)
                    if outer.endswith((".json", ".body", ".form")):
                        payload = values
                # A reqwest builder alone does not perform I/O.
                while builder.parent and builder.parent.type in ("field_expression", "call_expression"):
                    builder = builder.parent
                if not re.search(r"\.send\s*\(", text(builder)):
                    continue
                n = builder
            if method == "SEND" and not semantic.receiver(n, invocation):
                continue
            self.outgoing.append((path, lang, fn, n, method, url, payload))
        return "error" if root.has_error else "generic"

    def columns(self):
        for name in sorted(self.tables):
            if len(self.entities[name]) == 1:
                path, props = self.entities[name][0]
                for prop, line in props:
                    yield dict(table=name.lower(), column=re.sub(r"(?<=[a-z0-9])([A-Z])", r"_\1", prop).lower(),
                               file=path, line=line)

    def local(self, path, fn, name, pos):
        return [(n, value) for n, value in self.variables.get((path, fn, name), ()) if n.end_byte <= pos]

    def resolve(self, path, fn, node):
        for _ in range(6):
            value = literal(node)
            if value:
                return value
            if not IDENT.fullmatch(text(node)):
                break
            defs = self.local(path, fn, text(node).lstrip("$"), node.start_byte)
            if len(defs) != 1:
                break
            node = defs[0][1]
        return ""

    def flows(self, native, methods):
        pending, internal = [], []
        for path, lang, fn, node, verb, url, payload in self.outgoing:
            if lang == "python" and verb == "OPEN":
                req = url
                if IDENT.fullmatch(text(req)):
                    defs = self.local(path, fn, text(req), node.start_byte)
                    if len(defs) == 1:
                        req = defs[0][1]
                if req.type == "call":
                    name, values = invocation(req)
                    if name.endswith(".Request") and values:
                        url = values[0]
                        payload = [v for v in values[1:] if text(field(v, "name")) == "data"]
                        if len(values) > 1 and values[1].type != "keyword_argument":
                            payload = values[1:2]
                if not payload:
                    verb = "GET"
            request_steps, gaps = [], set()
            if verb == "SEND":
                request = semantic.request(self, path, fn, node, url, payload, invocation, unpack)
                if not request:
                    continue
                verb, url, payload, request_steps, gaps = request
            url = unpack(url)
            dest, configured = self.config.address(self, path, fn, url, semantic.receiver(node, invocation))
            if not dest and url and not configured:
                dest = self.resolve(path, fn, url)
            endpoint = scanner.http_endpoint(dest)
            if verb == "SMTP":
                endpoint = ("email", "SMTP")
                gaps.add("smtp_runtime")
            elif configured:
                gaps.add("runtime_config")
            if dest and not endpoint and (configured or verb == "SEND") and not dest.startswith("/"):
                dest = ""
            if dest and not endpoint:
                if dest.startswith("/") and methods[path] == "generic":
                    link = cross_language.service_request(
                        verb, dest, payload, self.indexes[path].at(node, "request"))
                    if link:
                        internal.append(link)
                continue
            if not request_steps and not endpoint and verb == "GET" and not re.search("http|client|requests", text(node), re.I):
                continue
            trace = Slice(self, lang)
            trace.gaps.update(gaps)
            if not endpoint:
                trace.gaps.add("endpoint_unknown")
            if payload and all(re.fullmatch(r"(?i)(?:content:\s*)?(?:null|nil|none)", text(v)) for v in payload):
                trace.gaps.add("empty_body")
            if not payload and (verb != "GET" or not literal(url) or "?" in dest):
                trace.gaps.add("payload_unknown")
            if methods[path] == "error":
                trace.gaps.add("parse_error")
            for value in payload:
                trace.follow(path, fn, value)
                trace.step(path, value, "payload")
            for stmt in request_steps:
                trace.step(path, stmt, "request_setup")
            if url and configured:
                for source in self.config.steps:
                    trace.step(path, source, "endpoint")
                trace.step(path, url, "endpoint")
            trace.step(path, node, "send")
            flow = Flow(lang, endpoint[1] if endpoint else "chưa xác định",
                        trace.steps, sorted(trace.fields), sorted(trace.gaps))
            pending.append((cross_language.route(lang, fn), flow, trace.request_fields))
        cross_language.link(native, self.routes, pending, internal)
        for _, flow, _ in pending:
            for step in flow.steps:
                if step.file not in self.indexes:
                    self.indexes[step.file] = CodeIndex(step.file, native[step.file])
            if not validate(flow, self.indexes):
                methods[flow.steps[-1].file] = "error"
                continue
            from .ai_extractor import attach_review
            sink = to_sink(flow)
            attach_review(sink, self.indexes[flow.steps[-1].file])
            yield sink


class Slice:
    def __init__(self, project, lang):
        self.project, self.lang = project, lang
        self.steps, self.fields, self.gaps, self.request_fields = [], set(), set(), set()
        self.seen = set()
        self.bound = {}

    def step(self, path, node, operation):
        row = self.project.indexes[path].at(node, operation)
        if row not in self.steps:
            self.steps.append(row)
        if "[REDACTED]" in row.text or len(row.text) >= 500:
            self.gaps.add("incomplete_context")

    def writes(self, path, fn, name, pos, depth, key=None):
        defs = self.project.local(path, fn, name, pos)
        writes, uncertain = reaching_writes(self.project.relations, path, fn, name,
                                            defs[-1][0].end_byte if defs else 0, pos, key)
        if writes and (uncertain or len(defs) > 1):
            self.gaps.add("conditional_write")
        for write in writes[:24]:
            self.follow(path, fn, write.value, depth+1)
            self.step(path, write.statement, "property_write")
        if len(writes) > 24:
            self.gaps.add("limit")
        return bool(writes)

    def follow(self, path, fn, node, depth=0):
        node = unpack(node)
        if not node or (path, node, tuple(self.bound.items())) in self.seen:
            return
        if depth > 40 or len(self.seen) >= 320:
            self.gaps.add("limit")
            return
        self.seen.add((path, node, tuple(self.bound.items())))
        kind, expr = node.type, text(node)
        if kind in ("integer_literal", "true", "false", "null", "boolean", "none"):
            return
        if "comment" in kind or kind in ("type_identifier", "predefined_type", "implicit_type"):
            return
        if "string" in kind and not ("interpolat" in kind or kind == "string" and expr.lower().startswith(("f'",'f"'))):
            return
        if kind in ("pair", "keyword_argument", "key_value_pair", "assignment_expression", "array_element_initializer",
                    "named_argument", "keyed_element"):
            value = field(node, "value") or field(node, "right")
            if node.named_children:
                self.follow(path, fn, value or node.named_children[-1], depth + 1)
            return
        if kind in ("binary_expression", "conditional_expression", "comparison_operator", "unary_expression",
                    "ternary_expression", "lambda_expression"):
            self.gaps.add("transformation")
        lookup = re.fullmatch(r"""(\w+(?:\.\w+)*)\[['"](\w+)['"]\]""", expr)
        member = MEMBER.fullmatch(expr)
        getter = re.fullmatch(r"(\w+)\.get([A-Z]\w*)\(\)", expr)
        if member or lookup or getter:
            base = re.split(r"\.|\?|->|::|\[", expr)[0].lstrip("$")
            key = member[1] if member else (lookup or getter)[2]
            if self.writes(path, fn, base, node.start_byte, depth, key):
                return
            self.fields.add(key)
            if base in parameters(fn) or (self.lang == "python" and base == "request"):
                self.request_fields.add(key)
            self.step(path, node, "property")
            return
        if IDENT.fullmatch(expr):
            name = expr.lstrip("$")
            defs = self.project.local(path, fn, name, node.start_byte)
            written = self.writes(path, fn, name, node.start_byte, depth)
            if len(defs) == 1:
                assign, value = defs[0]
                if written and (value.type in ("object_creation_expression", "composite_literal", "dictionary", "object", "array_creation_expression", "call_expression", "table_constructor") and
                                re.fullmatch(r"(?:new +)?[\w.<>]*(?:::new)?\s*(?:\(\)|\{\}|\[\])", text(value))):
                    return
                self.follow(path, fn, value, depth + 1)
                self.step(path, assign, "assignment")
                return
            if written:
                return
            if (fn, name) in self.bound:
                caller_scope, argument = self.bound[fn, name]
                self.follow(path, caller_scope, argument, depth+1)
                self.step(path, node, "parameter_source")
                return
            params = parameters(fn)
            if not defs and fn and name in params:
                choices = list(callers(self.project, self.lang, path, fn, invocation, parameters))
                if choices:
                    if len(choices) > 1:
                        self.gaps.add("multiple_callers")
                    for origin, outer, caller, args, binding, bridge in choices[:4]:
                        arg = args[params.index(name)]
                        if bridge:
                            names, dispatcher, use, values, enclosing, supplied = bridge
                            if text(arg) not in names:
                                self.follow(origin, outer, arg, depth+1)
                                continue
                            saved = self.bound.copy()
                            for key, supplied_arg in zip(parameters(dispatcher), supplied):
                                self.bound[dispatcher, key] = (outer, supplied_arg)
                            self.follow(origin, dispatcher, values[names.index(text(arg))], depth+1)
                            self.bound = saved
                            self.step(origin, enclosing, "binding")
                            self.step(origin, use, "callback_input")
                        else:
                            self.follow(origin, outer, arg, depth+1)
                        if binding:
                            self.step(binding[1], binding[2], "implementation")
                        self.step(origin, caller, "binding")
                        self.step(path, node, "parameter_source")
                    return
                route = cross_language.route(self.lang, fn)
                if route and re.search(r"(?i)citizen[-_]?id|passport|cccd|identity[-_]?card", route[1]) and re.search(
                        r"(?i)file|image|photo|scan", name):
                    for child in fn.named_children:
                        if child.type in ("attribute_list", "modifiers") and re.search(
                                r"(?i)citizen[-_]?id|passport|cccd|identity[-_]?card", text(child)):
                            self.step(path, child, "request")
                    self.fields.add("identity_document")
                    self.step(path, node, "identity_document")
                    return
                self.request_fields.add(name)
            self.step(path, node, "source")
            self.gaps.add("parameter")
            return
        if kind in CALLS:
            callee, args = invocation(node)
            receiver = transformation.receiver(callee)
            if receiver:
                target = field(field(node, "function"), "expression") or field(field(node, "function"), "object") or field(node, "object")
                if target:
                    self.follow(path, fn, target, depth + 1)
                else:
                    self.gaps.add("unknown_function")
            elif not transformation.ARGUMENT.fullmatch(re.split(r"::|->|\.", callee)[-1]):
                self.gaps.add("unknown_function")
            for arg in args:
                self.follow(path, fn, arg, depth + 1)
            self.step(path, node, "stringify" if "json" in callee.lower() else "transformation")
            return
        if kind == "object_creation_expression":
            if not transformation.WRAPPER.search(expr):
                self.gaps.add("unknown_function")
            children = [c for c in node.named_children if c.type in ("argument_list", "initializer_expression")]
        else:
            children = node.named_children
        for child in children:
            if kind == "anonymous_object_creation_expression" and child.next_sibling and child.next_sibling.type == "=":
                continue
            self.follow(path, fn, child, depth + 1)


def to_sink(flow):
    send = flow.steps[-1]
    rows = [asdict(step) for step in flow.steps]
    dest = scanner.http_endpoint("https://" + flow.endpoint)
    return dict(file=send.file, line=send.line, tu_dong=send.line,
                den_dong=send.line + send.text.count("\n"), snippet=send.text, dong=send.text,
                endpoint=flow.endpoint, kind="email" if flow.endpoint == "SMTP" else dest[0] if dest else "http_ngoai",
                sources=rows[-1:], fragments=rows[:-1], ir=flow.as_dict(), generic=True,
                flow="\n".join(r["text"] for r in rows),
                ast=dict(steps=rows, flags=flow.gaps, fields=flow.fields, payload_flags=flow.gaps))
