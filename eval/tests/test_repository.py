"""Offline corpus integrity checks, including installations without the private archives."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repository as bench


class RepositoryTests(unittest.TestCase):
    def test_frozen(self):
        cases = bench.corpus()
        self.assertEqual(sum(len(c["code"]) for c in cases), 47)
        self.assertEqual(sum(bench.repo(c) == "repo-02" for c in cases), 8)

    def test_anchor(self):
        case = {"id":"example","code":[{"file":"a.sql","line":2,"text":"INSERT INTO items"}]}
        files = {"b.sql":"-- header\nINSERT INTO app.items"}
        self.assertEqual(bench.match(case, files), ({"a.sql":"b.sql"}, ["schema_prefix"]))
        with self.assertRaises(ValueError):
            bench.match(case, {**files, "c.sql":files["b.sql"]})
        with self.assertRaises(ValueError):
            bench.match(case, {"a.sql":"INSERT INTO items"})

    def test_local_import_cycle(self):
        files = {"a.js":'import "./b";', "b.js":'require("./a.js")', "c.js":"unused"}
        self.assertEqual(set(bench.closure(files, ["a.js"])), {"a.js", "b.js"})

    def test_archive(self):
        with tempfile.TemporaryDirectory() as work, patch.object(bench, "LOCAL", Path(work)):
            self.assertIsNone(bench.archive("test"))
            with zipfile.ZipFile(Path(work)/"test.zip","w") as z:
                z.writestr("sample/main.js","export default 1")
                z.writestr("sample/node_modules/vendor.js","unused")
            self.assertEqual(bench.archive("test")[1], {"main.js":"export default 1"})
            (Path(work)/"test.json").write_text('{"sha256":"wrong"}')
            with self.assertRaises(ValueError):
                bench.archive("test")

    def test_controls_are_separate_and_parseable(self):
        base = bench.ROOT / "eval/repository-fixtures"
        self.assertEqual({p.name for p in base.iterdir() if p.is_dir()},
                         {c["id"] for c in bench.corpus() if bench.repo(c) == "repo-02"})
        for folder in base.iterdir():
            if not folder.is_dir():
                continue
            files = bench.scanner.load_repo(str(folder))
            self.assertTrue(files)
            for path, src in files.items():
                self.assertFalse(bench.parse(path, src).root_node.has_error, path)
