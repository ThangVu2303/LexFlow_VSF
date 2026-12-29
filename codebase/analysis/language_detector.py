"""Local language identification; no code execution or network lookups."""
from pathlib import PurePosixPath
import re

NATIVE = {"javascript", "typescript", "tsx"}
CONFIG = {"config", "json", "xml", "yaml", "toml", "sql", "prisma", "properties"}
EXTENSIONS = {
    "javascript": "js jsx mjs cjs", "typescript": "ts mts cts", "tsx": "tsx",
    "csharp": "cs csx", "python": "py pyw", "java": "java", "kotlin": "kt kts",
    "go": "go", "php": "php phtml", "ruby": "rb rake", "rust": "rs", "swift": "swift",
    "cpp": "cpp cxx cc hpp hxx", "c": "c h", "objc": "m mm", "dart": "dart",
    "lua": "lua", "elixir": "ex exs", "erlang": "erl hrl", "scala": "scala sc",
    "bash": "sh bash zsh", "powershell": "ps1 psm1", "cobol": "cbl cob cpy",
    "haskell": "hs", "clojure": "clj cljs", "r": "r", "perl": "pl pm",
    "fsharp": "fs fsx", "fortran": "f f90 f95", "groovy": "groovy gradle",
    "apex": "cls trigger", "abap": "abap", "solidity": "sol", "pascal": "pas",
    "julia": "jl", "zig": "zig", "vue": "vue", "svelte": "svelte", "html": "html htm",
    "graphql": "graphql gql", "proto": "proto", "json": "json jsonc", "yaml": "yml yaml",
    "xml": "xml csproj vbproj fsproj", "toml": "toml", "sql": "sql psql plsql",
    "prisma": "prisma", "properties": "properties", "config": "ini config sln",
}
BY_EXT = {ext: lang for lang, exts in EXTENSIONS.items() for ext in exts.split()}
LABELS = {"javascript": "JavaScript", "typescript": "TypeScript", "tsx": "TSX",
          "csharp": "C#", "cpp": "C++", "php": "PHP", "fsharp": "F#", "cobol": "COBOL",
          "json": "JSON", "yaml": "YAML", "sql": "SQL", "xml": "XML", "config": "Cấu hình",
          "abap": "ABAP", "unknown": "Chưa nhận diện"}


def detect(path, source=""):
    name = PurePosixPath(path).name.lower()
    if name == ".env.example":
        return "config"
    ext = PurePosixPath(name).suffix[1:]
    if ext in BY_EXT:
        return BY_EXT[ext]
    if source.startswith("#!"):
        match = re.search(r"\b(python|ruby|node|bash|perl)\d*", source[:160].splitlines()[0])
        if match:
            return "javascript" if match[1] == "node" else match[1]
    if source.lstrip().startswith("<?php"):
        return "php"
    # A grammar name can itself be an uncommon extension, e.g. .nim or .gleam.
    if ext and re.fullmatch("[a-z]{1,24}", ext):
        try:
            from tree_sitter_language_pack import SupportedLanguage
            from typing import get_args
            if ext in get_args(SupportedLanguage):
                return ext
        except ImportError:
            pass
    return "unknown"
