"""Call edges and bounded, per-caller argument environments. No runtime imports."""
from collections import defaultdict, deque
from . import limit
from .parser import args, field, text
import re
from .symbols import FUNCTIONS, ancestor


def owner(node):
    return ancestor(node, FUNCTIONS | {"program"})


class CallGraph:
    def __init__(self, index, entries):
        self.index = index
        self.entries = set(entries or ())
        self.edges = defaultdict(list)
        self.incoming = defaultdict(list)
        self.callbacks = defaultdict(list)
        self.depth = limit("CALL_GRAPH_DEPTH", 16, 48)
        self.cap = limit("CALL_GRAPH_PATHS", 8, 64)
        for call in index.calls:
            parent = owner(call)
            target = index.targets.get(call)
            if target:
                self.edges[parent].append(target)
                self.incoming[target].append((parent, call))
            for arg in args(call):
                fn = arg if arg.type in FUNCTIONS else (
                    index.resolve(arg, text(arg)) if arg.type == "identifier" else None)
                if fn and fn.type in FUNCTIONS:
                    self.edges[parent].append(fn)
                    self.incoming[fn].append((parent, None))
                    self.callbacks[fn].append(call)
        # JSX event registration is a callback edge, never a positional invocation.
        for expr in index.jsx_events:
            fn = expr if expr.type in FUNCTIONS else index.resolve(expr, text(expr))
            if fn and fn.type in FUNCTIONS:
                parent = owner(expr)
                self.edges[parent].append(fn)
                self.incoming[fn].append((parent, None))
        # A helper file referenced from another entry is not itself a new application root.
        deps = {index.path(fn) for fn, links in self.incoming.items()
                if any(index.path(src) in self.entries and index.path(src) != index.path(fn)
                       for src, _ in links)}
        roots = self.entries - deps or self.entries
        self.roots = {tree.root_node for tree in index.trees.values()}
        # Preserve function expressions used as immediately invoked entry points.
        for call in index.calls:
            if call.named_children and call.named_children[0].type == "parenthesized_expression":
                group = call.named_children[0]
                if group.named_children and group.named_children[0].type in FUNCTIONS:
                    fn = group.named_children[0]
                    self.edges[owner(call)].append(fn)
                    self.incoming[fn].append((owner(call), call))
        exported = {index.path(fn) for fn in index.functions if ancestor(fn, {"export_statement"})}
        for fn in index.functions:
            if owner(fn).type != "program" or index.path(fn) not in roots:
                continue
            if ancestor(fn, {"export_statement"}) or index.path(fn) not in exported:
                self.roots.add(fn)
        self.distance = {}
        queue = deque((n, 0) for n in self.roots)
        while queue:
            node, depth = queue.popleft()
            if node in self.distance:
                continue
            self.distance[node] = depth
            queue.extend((child, depth + 1) for child in self.edges[node])

    def role(self, call, env, host, url=""):
        """A notification is still checked and contributes to the aggregate finding."""
        path = url.split("?", 1)[0].split("#", 1)[0].rstrip("/")
        if (re.search(r"/oauth2?(?:/v2\.0)?/token$", path, re.I)
                or (host.startswith(("oauth.", "oauth2.")) and path.endswith("/token"))):
            return "authentication"
        if host == "api.telegram.org" and re.search(r"/send(?:Message|Photo|Document)$", path, re.I):
            return "notification"
        if not self.entries or self.index.path(call) in self.entries:
            return "primary"
        names = [text(field(site, "function")) for site in env.values() if site]
        notification = any(re.search(r"notify|notification|alert|send(?:Telegram|Slack|Discord)|webhook",
                                     name, re.I) for name in names)
        if notification and host in ("api.telegram.org", "hooks.slack.com", "discord.com", "discordapp.com"):
            return "notification"
        return "related"

    def routes(self, call):
        """Separate invocations of a shared wrapper. Bound cycles and path explosion."""
        start = owner(call)
        if self.entries and start not in self.distance:
            return []
        paths = []
        queue = deque([(start, {}, frozenset())])
        remaining = self.cap * self.depth * 4
        while queue and len(paths) < self.cap and remaining:
            remaining -= 1
            fn, env, seen = queue.popleft()
            parents = [(p, c) for p, c in self.incoming[fn]
                       if p not in seen and p != fn and (not self.entries or p in self.distance)]
            if len(seen) >= self.depth:
                paths.append((env, True))
                continue
            if not parents:
                paths.append((env, fn not in self.roots and bool(self.incoming[fn])))
                continue
            for parent, caller in parents[:self.cap + 1]:
                queue.append((parent, {**env, fn: caller}, seen | {fn}))
        if queue or not paths:
            paths.append(({}, True))
        return paths
