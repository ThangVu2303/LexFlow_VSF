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
                    sink = paths[-1]["sink"]
                    if "ast" in sink:
                        self.assertEqual({s["file"] for s in sink["ast"]["steps"]},
                                         {"route.ts", "relay.ts", "gateway.ts"})
                    else:
                        self.assertEqual([s["file"] for s in sink["via"]], ["relay.ts", "gateway.ts"])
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

    def test_replay_multiline_evidence(self):
        key = "dt-r02-008"
        case = json.loads(read_cases("benchmark.csv")[key]["input"])
        sink = tools.scan_case(case)["sinks"][0]
        with (HERE.parent / "traces/run-2.jsonl").open(encoding="utf-8-sig") as trace:
            reply = next(e["output"] for e in map(json.loads, trace)
                         if e["case"] == key and e.get("model", "").endswith("terra"))
        with patch.object(verify, "call_model", return_value={"text": reply}):
            path = verify.verify_path_llm(sink, tools.scan_case(case)["columns"])
        self.assertEqual([q["line"] for q in path["trich_dan"]], [27, 38, 41])
        self.assertEqual(rules.evaluate_c1([dict(path, sink=sink)])["trang_thai"], "KICH_HOAT")
        self.assertEqual(verify._validate_quotes(sink, path["trich_dan"]), path["trich_dan"])
        path["trich_dan"][0]["line"] += 1
        self.assertFalse(verify._validate_quotes(sink, path["trich_dan"]))

    def test_separated_quotes_and_unrelated_neighbor(self):
        source = "const info = user.phone;\nconst msg = user.email;\nfetch(URL, {body:msg});"
        sink = scanner.find_sinks({"app.ts": source.replace("URL", '"https://api.openai.com"')})[0]
        self.assertTrue(verify._validate_quotes(sink, "user.email … body:msg"))
        self.assertFalse(verify._validate_quotes(sink, "user.phone … body:msg"))

    def test_mixed_sources(self):
        sink = {"file": "api.ts", "snippet": "send(payload)",
                "fragments": [{"file": "another.ts", "line": 1, "text": "user.email"}]}
        for bad in [["user.email", "send(payload)"], ["send(payload)", "invented"], [], [None]]:
            self.assertFalse(verify._validate_quotes(sink, bad))

    def test_match_route_and_used_fields(self):
        files = {"ui.tsx": 'fetch("/api/ask", {body:JSON.stringify({who:user.full_name, other:user.phone})})',
                 "other.ts": 'fetch("/api/else", {body:JSON.stringify({who:user.email})})',
                 "app/api/ask/route.ts": """export async function POST(req) {
 const {who, other} = await req.json();
 const system = "Context " + who;
 const payload = {system};
 return fetch("https://api.anthropic.com/v1/messages", {body: JSON.stringify(payload)});
}"""}
        sink = tools._context({}, files, [])["sinks"][0]
        self.assertEqual([r["fields"] for r in sink["requests"]], [["who"]])
        self.assertNotIn("user.email", verify.evidence_text(sink))
        self.assertIn("user.full_name", verify.evidence_text(sink))
        result = verify.verify_path_rule(sink, [{"table": "users", "column": "full_name"}])
        self.assertEqual(result["truong_ca_nhan"], ["users.full_name"])

    def test_email_argument_chain(self):
        files = {"mail.ts": """export function deliver(recipient) {
 return fetch("https://api.resend.com/emails", {body: JSON.stringify({to: recipient})});
}""", "relay.ts": """export function forwardMail(target) {
 return deliver(target);
}"""}
        for expr, expected in [("user.email", "KICH_HOAT"), ("process.env.ADMIN_ADDRESS", "KHONG_KICH_HOAT"),
                               ("unresolved", "CAN_LUAT_SU")]:
            with self.subTest(expr=expr):
                files["app.ts"] = "forwardMail(" + expr + ");"
                paths = tools.verify_paths(scanner.find_sinks(files), [], "rule")
                self.assertEqual(rules.evaluate_c1(paths)["trang_thai"], expected)
        self.assertEqual(verify.email_recipient("const to = req.body.email;\nsend({to, subject})"), "dong")
        self.assertEqual(verify.email_recipient('const addr = "admin@example.org";\nsend({to: addr})'), "co_dinh")

    def test_insufficient_is_not_negative(self):
        sink = {"snippet": "fetch(URL, payload)", "kind": "ai_nuoc_ngoai"}
        for gap in (True, False):
            response = dict(xac_nhan=False, nguon="khong_ro", thieu_bang_chung=gap, bang_chung=[])
            with patch.object(verify, "call_model", return_value={"text": json.dumps(response)}):
                paths = tools.verify_paths([sink], [], "hybrid")
            result = rules.evaluate_c1(paths)
            self.assertEqual(result["trang_thai"], "CAN_LUAT_SU" if gap else "KHONG_KICH_HOAT")
            self.assertEqual(result.get("thieu_bang_chung", False), gap)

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
