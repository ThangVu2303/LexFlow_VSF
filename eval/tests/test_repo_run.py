"""Exercise the real CLI runner without network calls or numbered files in the workspace."""
from pathlib import Path
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo_run
from repo_run import ai, repo, run_eval


class HybridRepositoryTests(unittest.TestCase):
    def test_cost(self):
        self.assertEqual(repo_run.total_cost([0, "0.003", 0.01]), "0.013")
        self.assertEqual(repo_run.total_cost([None, 0.01]), "")
        self.assertEqual(repo_run.total_cost([]), "")

    def test_missing_archive_before_model(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(repo, "LOCAL", Path(folder)), \
                patch.object(ai, "post_json") as api, patch.dict(os.environ, LEXFLOW_MODE="hybrid"):
            with self.assertRaisesRegex(SystemExit, "SHA-256"):
                run_eval.main(["--repository"])
            api.assert_not_called()

    @unittest.skipUnless(all((repo.LOCAL / f"repo-0{i}.zip").exists() for i in range(1, 4))
                         and all((repo.ROOT / f"eval/run-{n}.csv").exists() for n in (4, 7, 8)), "Local archives and runs 4, 7 and 8 required")
    def test_numbered_run(self):
        reply = {"choices": [{"message": {"content": "[]"}}],
                 "usage": {"prompt_tokens": 10, "completion_tokens": 2, "cost": 0.001}}
        with tempfile.TemporaryDirectory() as work, patch.object(run_eval, "ROOT", work), \
                patch.object(run_eval, "TRACES", str(Path(work)/"traces")), \
                patch.dict(os.environ, LEXFLOW_MODE="hybrid"), \
                patch.multiple(ai, MODEL_PROVIDER="openrouter", MODEL_NAME="test/model", API_KEY="dummy-key"), \
                patch.object(ai, "post_json", return_value=reply) as api, \
                contextlib.redirect_stdout(io.StringIO()) as stdout:
            folder = Path(work) / "eval"
            folder.mkdir()
            shutil.copyfile(repo.ROOT / "eval/run-4.csv", folder / "run-4.csv")
            shutil.copyfile(repo.ROOT / "eval/run-7.csv", folder / "run-7.csv")
            shutil.copyfile(repo.ROOT / "eval/run-8.csv", folder / "run-8.csv")
            self.assertEqual(run_eval.main(["--repository"]), 0, stdout.getvalue())
            path = str(folder / "run-9.csv")
            rows = run_eval.read_csv(path)[1]
            self.assertEqual(len(rows), 12)
            self.assertTrue(all(r["input"] == "repository:" + r["id"] for r in rows))
            self.assertTrue(all(repo_run.marks(r)["pass"] == int(r["pass"]) for r in rows))
            self.assertEqual(run_eval.grade(path)["total"], 12)
            self.assertEqual(run_eval.grade(path)["trace_mismatch"], [])
            self.assertEqual(run_eval.main(["--score", path]), 0)
            result = json.loads((folder/"run-9.repository.json").read_text(encoding="utf8"))
            self.assertEqual(result["run_4_correct"]["pass"], 6)
            self.assertEqual(result["run_7_correct"]["pass"], 10)
            self.assertEqual(len(result["changes_vs_run_7"]), 12)
            self.assertEqual(result["run_8_correct"]["pass"], 10)
            self.assertEqual(len(result["changes_vs_run_8"]), 12)
            self.assertIn("skipped_no_new_evidence", result["second_pass"])
            self.assertEqual(len(result["coverage"]), 12)
            self.assertEqual(result["metrics"]["trich_dan_dung"]["total"], 10)
            self.assertEqual(len(result["flow_states"]), 12)
            self.assertGreaterEqual(api.call_count, 12)
            self.assertEqual(result["tokens_in"], api.call_count * 10)
            self.assertAlmostEqual(float(result["cost_usd"]), api.call_count * 0.001)
            trace = (Path(work)/"traces/run-9.jsonl").read_text(encoding="utf8")
            self.assertEqual(json.loads(trace.splitlines()[0])["dataset"], "repository")
            self.assertNotIn('"input":', trace)
            self.assertIn('"kind": "decision"', trace)
            self.assertEqual(json.loads(trace.splitlines()[0])["analysis_version"], 11)
            self.assertFalse(run_eval.grade(path)["trace_mismatch"])

            rows[0]["error"] = "HTTP 429"
            run_eval.write_csv(path, list(rows[0]), rows)
            self.assertEqual(run_eval.main(["--retry-errors", path]), 0)
            retry = next(folder.glob("retry-run-9-*.csv"))
            recovered = run_eval.read_csv(str(retry))[1]
            self.assertEqual([r["id"] for r in recovered], [rows[0]["id"]])
            self.assertEqual(recovered[0]["error"], "")
            self.assertTrue(recovered[0]["cost_usd"])
            self.assertEqual(run_eval.read_csv(path)[1][0]["error"], "HTTP 429")
