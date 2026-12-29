"""Use the same inclusion policy for directories and uploaded archives."""
from collections import Counter
from pathlib import PurePosixPath
import re

EXCLUDED_DIRS = {"node_modules", ".next", ".git", "dist", "build", ".vercel", ".turbo",
                 "coverage", "bin", "obj", "vendor", "target", ".gradle", ".venv",
                 "venv", "__pycache__", ".idea", ".vs", ".nuxt", "out", ".cache",
                 ".pytest_cache", ".ruff_cache", ".mypy_cache"}
ASSETS = set(("png jpg jpeg gif ico webp svg mp3 mp4 mov avi wav ogg flac woff woff2 ttf eot "
              "zip gz tar tgz 7z jar war rar pdf xlsx docx dll exe class pyc pdb so dylib wasm "
              "db sqlite sqlite3 csv tsv jsonl map lock log css scss md mdx rst txt min "
              "xls ppt pptx doc psd mkv webm bmp tiff msi").split())
TEST_PATH = re.compile(r"(?i)(?:^|/)(?:__tests__|tests?|specs?|fixtures|[^/]+\.tests?)/|(?:[._]test|[._]spec|Tests?)\.\w+$")


def test_file(path):
    return bool(TEST_PATH.search(path.replace("\\", "/")))


LOCKS = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "composer.lock", "go.sum", ".gitignore", ".gitattributes", ".editorconfig",
         ".dockerignore", "license", "readme", "changelog", "authors", ".prettierignore"}
PRIVATE = re.compile(r"(?i)^(?:\.env(?:\..*)?|\.npmrc|\.netrc|credentials.*|secrets?\..*|"
                     r"id_(?:rsa|ed25519).*|.*\.(?:pem|pfx|key|keystore|p12|crt|der))$")


class Inventory(dict):
    """Mapping for scanner compatibility. Never retain skipped contents."""
    def __init__(self):
        super().__init__()
        self.skipped = Counter()
        self.examples = []

    def skip(self, reason, path):
        self.skipped[reason] += 1
        if len(self.examples) < 12 and reason in {"large", "unreadable", "budget"}:
            self.examples.append(path[:250])

    def read_file(self, path, size, opener, max_bytes, remaining=None):
        p = PurePosixPath(path.lower())
        name = p.name
        if (EXCLUDED_DIRS.intersection(p.parts[:-1]) or name in LOCKS or
                name.endswith((".min.js", ".generated.cs", ".g.cs", ".designer.cs"))):
            self.skip("generated", path)
        elif name != ".env.example" and PRIVATE.fullmatch(name):
            self.skip("private", path)
        elif p.suffix[1:] in ASSETS:
            self.skip("asset", path)
        elif size > max_bytes:
            self.skip("large", path)
        else:
            with opener() as f:
                raw = f.read(max_bytes + 1)
            if remaining is not None and len(raw) > remaining:
                raise OverflowError
            if len(raw) > max_bytes:
                self.skip("large", path)
            elif b"\0" in raw[:4096] and not raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                self.skip("binary", path)
            else:
                encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
                try:
                    self[path] = raw.decode(encoding)
                except UnicodeError:
                    self.skip("unreadable", path)
            return len(raw)
        return 0
