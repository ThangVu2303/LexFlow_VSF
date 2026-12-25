"""Offline regression tests for complete source snippets and hybrid evidence."""
import csv
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "codebase"))
import rules
import scanner
import service
import tools
import verify


def read_cases(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


class FlowTests(unittest.TestCase):
    def test_full_source(self):
        for key, row in read_cases("benchmark-context.csv").items():
            with self.subTest(case=key):
                ctx = tools.scan_case(json.loads(row["input"]))
                labels = tools.classify_columns(ctx["columns"], "", "rule")
                paths = tools.verify_paths(ctx["sinks"], [l for l in labels if l["nhom"] == "pii_co_ban"], "rule")
                result = rules.evaluate(ctx["case"], labels, paths, ctx["consent"])
                for group in ("C1", "C2"):
                    self.assertEqual(result[group]["trang_thai"], row[group], group)
                if key == "staff":
                    self.assertEqual([s["file"] for s in paths[-1]["sink"]["via"]], ["relay.ts", "gateway.ts"])
                if key == "unused-endpoint":
                    self.assertFalse(paths)

    def test_fragment_context(self):
        cases = read_cases("benchmark.csv")
        for key, marker in [("dt-r02-001", "audio/mp4"), ("dt-r02-002", "sendResend"),
                            ("dt-r02-004", "user.full_name"), ("dt-r02-008", "u.full_name")]:
            with self.subTest(case=key):
                ctx = tools.scan_case(json.loads(cases[key]["input"]))
                sink = ctx["sinks"][0]
                self.assertIn(marker, verify.evidence_text(sink))
                if key == "dt-r02-001":
                    self.assertTrue(ctx["consent"]["thieu_pham_vi"])
                if key == "dt-r02-004":
                    self.assertTrue(sink["dich_tu_mo_ta"])
                    self.assertEqual(verify.verify_path_rule(sink, [])["nguon"], "khong_ro")

    def test_quote_must_come_from_code(self):
        sink = {"snippet": "fetch(URL, data)", "mo_ta": "private description",
                "fragments": [{"file": "form.ts", "line": 3, "text": "data = user.email"}]}
        for quote, source in [("user.email", "he_thong"), ("private description", "khong_ro")]:
            reply = dict(xac_nhan=True, nguon="he_thong", truong_ca_nhan=[], bang_chung=quote)
            with patch.object(verify, "call_model", return_value={"text": json.dumps(reply)}):
                self.assertEqual(verify.verify_path_llm(sink, [])["nguon"], source)

    def test_fixed_recipient_with_personal_body(self):
        code = 'resend.emails.send({to: process.env.ADMIN_ADDRESS, text: user.phone})'
        sink = scanner.find_sinks({"mail.ts": code})[0]
        result = verify.verify_path_rule(sink, [{"table": "users", "column": "phone"}])
        self.assertEqual(result["truong_ca_nhan"], ["users.phone"])

    def test_web_preview_and_verifier_share_evidence(self):
        case = json.loads(read_cases("benchmark.csv")["dt-r02-008"]["input"])
        ctx = tools.scan_case(case)
        preview = service.preview(ctx, "hybrid")["model_kiem_chung"]["doan_code"][0]
        reply = dict(xac_nhan=True, nguon="he_thong", truong_ca_nhan=["users.full_name"],
                     bang_chung="u.full_name")
        with patch.object(verify, "call_model", return_value={"text": json.dumps(reply)}) as model:
            paths = tools.verify_paths(ctx["sinks"], ctx["columns"], "hybrid")
            self.assertIn(preview["text"], model.call_args.args[1])
            self.assertEqual(paths[0]["bang_chung"], "u.full_name")

    def test_redaction(self):
        files = {"a.ts": 'fetch("https://api.openai.com/v1/responses", {})',
                 "b.ts": 'const payload = await source({ apiKey: "test-only-string" });'}
        sinks = scanner.find_sinks(files)
        scanner.case_context(files, sinks, "")
        text = verify.evidence_text(sinks[0])
        self.assertIn("[REDACTED]", text)
        self.assertNotIn("test-only-string", text)


if __name__ == "__main__":
    unittest.main()
