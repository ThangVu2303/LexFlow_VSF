"""Local, ordered facts. AST references stay in memory, never in reports."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Write:
    statement: object
    value: object
    member: str
    append: bool = False


class Relations:
    def __init__(self):
        self.writes = defaultdict(list)
        self.types = defaultdict(set)
        self.bindings = defaultdict(list)
        self.constants = defaultdict(list)

    def write(self, path, scope, name, member, statement, value, append=False):
        self.writes[path, scope, name].append(Write(statement, value, member, append))

    def declare(self, path, scope, name, typename):
        if name and typename and typename not in ("var", "auto", "dynamic"):
            self.types[path, scope, name].add(typename)

    def type_of(self, path, scope, name):
        for key in (scope, None):
            names = self.types.get((path, key, name))
            if names:
                return next(iter(names)) if len(names) == 1 else ""
        return ""

    def register(self, language, interface, implementation, path, node):
        self.bindings[language, interface].append((implementation, path, node))

    def implementation(self, language, interface):
        items = self.bindings.get((language, interface), ())
        return items[0] if len({item[0] for item in items}) == 1 else None
