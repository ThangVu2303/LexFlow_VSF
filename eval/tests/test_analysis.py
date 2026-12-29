"""V4 offline analysis tests. No provider calls."""
import io
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "codebase"), str(ROOT / "eval")]
import ai
import rules
import service
import tools
import verify
from analysis.parser import parse
import run_eval
import tempfile

API = '"https://api.openai.com/v1/responses"'
COLS = [{"table": "users", "column": c} for c in ("email", "full_name", "phone")]


def send(value):
    return "fetch(" + API + ", {body: JSON.stringify(" + value + ")});"


def scan(files):
    return tools._context({}, files, COLS)["sinks"]


def c1(files):
    return rules.evaluate_c1(tools.verify_paths(scan(files), COLS, "rule"))["trang_thai"]


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, LEXFLOW_ANALYZER="hybrid", AST_ENABLED="true")
        env.start()
        self.addCleanup(env.stop)

    def test_languages(self):
        for ext in ("js", "jsx", "ts", "tsx", "mjs", "cjs"):
            source = send("user.email")
            if ext.endswith("x"):
                source = "const view = <p>Xin chào</p>;\n" + source
            self.assertFalse(parse("a." + ext, source).root_node.has_error)
            self.assertEqual(c1({"a." + ext: source}), "KICH_HOAT")

    def test_comments_and_strings(self):
        self.assertEqual(scan({"a.ts": "// " + send("user.email") + "\nconst doc = '" + send("u.phone") + "';"}), [])

    def test_alias_and_same_name(self):
        files = {"src/api.ts": "export function dispatch(value: string) {" + send("value") + "}",
                 "src/local.ts": "export function dispatch(data) { return data }",
                 "wrong.ts": 'import {dispatch} from "@/local"; dispatch(user.phone);',
                 "right.ts": 'import {dispatch as pass} from "@/api"; pass(user.email);'}
        self.assertEqual(scan(files)[0]["ast"]["fields"], ["email"])
        self.assertEqual(c1(files), "KICH_HOAT")
        files["right.ts"] = files["right.ts"].replace("user.email", "product.sku")
        self.assertEqual(c1(files), "KHONG_KICH_HOAT")

    def test_return_value_and_shadow(self):
        source = """const val = user.email;
function pick(item) { return item.sku; }
function run() { const val = pick(product);
""" + send("val") + "}"
        self.assertEqual(c1({"a.ts": source}), "KHONG_KICH_HOAT")
        self.assertEqual(c1({"a.ts": source.replace("item.sku", "item.phone")}), "KICH_HOAT")

    def test_projection(self):
        for expr in ["obj.code", 'obj["code"]']:
            self.assertEqual(c1({"a.ts": 'const obj = {code: "abc", hidden: user.email};' + send(expr)}),
                             "KHONG_KICH_HOAT")
        self.assertEqual(c1({"a.ts": "const {email: key} = user;" + send("key")}), "KICH_HOAT")

    def test_conversion_and_interpolation(self):
        for expr in ("btoa(user.phone)", "Buffer.from(user.email).toString('base64')",
                     "people.map(x => x.full_name).join(',')", "`User: `".replace("User: ", "User: " + "$" + "{user.email}")):
            self.assertEqual(c1({"a.ts": send(expr)}), "KICH_HOAT", expr)

    def test_review(self):
        for value in ("mask(user.email)", "person[key]", "hash(user.phone)", "redact(user.email)", "users.reduce(sum)"):
            self.assertEqual(c1({"a.ts": send(value)}), "CAN_LUAT_SU", value)

    def test_recursive_calls(self):
        self.assertEqual(c1({"a.js": "function again(x) {return again(x);}" + send("again(user.email)")}),
                         "CAN_LUAT_SU")

    def test_depth(self):
        with patch.dict(os.environ, DATA_FLOW_MAX_DEPTH="1"):
            self.assertEqual(c1({"a.ts": "const a=user.email;const b=a;const c=b;" + send("c")}), "CAN_LUAT_SU")

    def test_incomplete_fallback(self):
        files = {"a.ts": "fetch(" + API + ", {"}
        self.assertIn("fallback", scan(files)[0])
        with patch.dict(os.environ, LEXFLOW_ANALYZER="ast"):
            self.assertFalse(scan(files))

    def test_consent_identity(self):
        cols = COLS + [{"table":"consents","column":c} for c in ("user_id","created_at","policy_version")]
        source = """function signup(user, other) {
 const alias = user;
 db.from('consents').insert({user_id:user.id, purpose:'newsletter'});
 const payload = {user_id:alias.id, purpose:'newsletter'};
}"""
        for who in ("user", "other"):
            ctx = tools._context({}, {"a.ts": source.replace("alias = user", "alias = " + who)}, cols)
            self.assertEqual(bool(ctx["consent"]["thieu_pham_vi"]), who == "other")

    def test_independent_quotes(self):
        sink = {"file":"a.ts","line":2,"snippet":"send(data)"}
        reply = dict(xac_nhan=True, nguon="he_thong", bang_chung=["send(data)", "fake()"])
        with patch.object(verify, "call_model", return_value={"text":json.dumps(reply)}):
            result = verify.verify_path_llm(sink, [])
        self.assertEqual(result["evidence_status"], "PARTIAL")
        self.assertEqual(result["trich_dan"][0]["text"], "send(data)")
        self.assertEqual(result["nguon"], "khong_ro")

    def test_second_pass(self):
        sink = {"file":"a.ts","line":2,"snippet":"send(data)",
                "expansion":[{"file":"a.ts","line":1,"text":"const data = user.email"}]}
        first = dict(xac_nhan=False, nguon="khong_ro", thieu_bang_chung=True)
        second = dict(xac_nhan=True, nguon="he_thong", bang_chung=["user.email"])
        with patch.object(verify, "call_model", side_effect=[{"text":json.dumps(r)} for r in [first,second]]) as model:
            self.assertTrue(verify.verify_path_llm(sink, [])["second_pass"])
            self.assertNotIn("const data",model.call_args_list[0].args[1])
            self.assertIn("const data",model.call_args_list[1].args[1])

    def test_supabase_projection(self):
        source = """const {data: row} = await db.from('users').select('sku,email').eq('id', id).single();
"""
        self.assertEqual(c1({"a.ts":source+send("row.email")}), "KICH_HOAT")
        self.assertEqual(c1({"a.ts":source+send("row.sku")}), "KHONG_KICH_HOAT")

    def test_demo_api(self):
        for suffix, expected in [("a", "KHONG_KICH_HOAT"), ("b", "KICH_HOAT"), ("c", "KHONG_KICH_HOAT")]:
            session = service.scan(dict(che_do="rule", demo_repo="repo_" + suffix))
            result = service.analyze(session["session_id"])
            self.assertEqual(result["su_dung"]["so_lan_goi_model"], 0)
            self.assertEqual(result["ket_qua"]["C1"]["trang_thai"], expected)
            if suffix == "c":
                self.assertEqual(result["ket_qua"]["C2"]["trang_thai"], "KICH_HOAT_NANG")

    def test_retry_only_failed_rows(self):
        source = ROOT / "eval/run-3.csv"
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "eval").mkdir()
            with patch.object(run_eval,"ROOT",tmp), patch.object(run_eval,"TRACES",tmp), \
                 patch.object(run_eval, "call_case", return_value=({"output":"ok","error":""}, [])) as call:
                self.assertEqual(run_eval.retry_errors(str(source)), 0)
                self.assertEqual(call.call_count, 1)
                self.assertEqual(call.call_args.args[2], "dt-r02-007")
                self.assertEqual(len(list(Path(tmp,"eval").glob("retry-*.csv"))), 1)

    def test_no_second_pass_on_same_context(self):
        sink = {"file":"a.ts", "line":1, "snippet":"fetch(url, body)"}
        response = dict(xac_nhan=False, nguon="khong_ro", thieu_bang_chung=True)
        with patch.object(verify,"call_model",return_value={"text":json.dumps(response)}) as model:
            verify.verify_path_llm(sink, [])
            self.assertEqual(model.call_count, 1)

    def test_imported_url(self):
        files = {"url.ts":"export const dest = " + API,
                 "lib/send.ts":"import {dest} from '../url'; fetch(dest,{body:user.phone});"}
        self.assertEqual(c1(files), "KICH_HOAT")

    def test_ast_redaction(self):
        files = {"api.ts":'const secret = "test-only-sensitive-string";\n'+send("{token:secret, data:user.email}")}
        self.assertNotIn("test-only-sensitive-string",json.dumps(scan(files)[0]["ast"]))

    def test_plaintext_not_sent(self):
        files = {"api.ts":"const email = user.email;\n" + send("{message:'stock update'}")}
        self.assertEqual(c1(files), "KHONG_KICH_HOAT")

    def test_static_skip_model(self):
        with patch.object(verify,"call_model",side_effect=AssertionError("unexpected call")):
            paths = tools.verify_paths(scan({"app.ts":send("user.email")}), COLS, "hybrid")
            self.assertFalse(paths[0]["_asked"])
            self.assertEqual(paths[0]["evidence_status"], "VERIFIED")

    def test_run3_audio_excerpts(self):
        with (ROOT / "traces/run-3.jsonl").open(encoding="utf-8-sig") as stream:
            reply = next(event["output"] for event in map(json.loads, stream)
                         if event["case"]=="dt-r02-001" and "terra" in str(event.get("model")))
        case = next(row for row in run_eval.load_items() if row["id"]=="dt-r02-001")
        sink = tools.scan_case(json.loads(case["input"]))["sinks"][0]
        with patch.object(verify, "call_model", return_value={"text":reply}):
            result = verify.verify_path_llm(sink, [])
            self.assertEqual(len(result["trich_dan"]), 2)
            self.assertEqual(result["evidence_status"], "PARTIAL")
            self.assertTrue(result["context_inferred"])
            self.assertEqual(result["nguon"], "he_thong")
            sink["mo_ta"] = "Dữ liệu thử nghiệm"
            self.assertEqual(verify.verify_path_llm(sink, [])["nguon"], "khong_ro")

    def test_incomplete_response(self):
        with patch.object(ai, "RETRY_WAITS", (1,)), patch.object(ai.time, "sleep") as sleep, \
                patch.object(ai, "_send", side_effect=[ai.IncompleteRead(b"partial"), {"ok": True}]):
            self.assertTrue(ai.post_json("https://example.org", {}, {})["ok"])
            sleep.assert_called_once()

    def test_incomplete_response_stops(self):
        with patch.object(ai, "RETRY_WAITS", (1,)), patch.object(ai.time, "sleep"), \
                patch.object(ai, "_send", side_effect=ai.IncompleteRead(b"partial")) as send:
            with self.assertRaisesRegex(RuntimeError, "IncompleteRead"):
                ai.post_json("https://example.org", {}, {})
            self.assertEqual(send.call_count, 2)

    def test_retry_after(self):
        err = HTTPError("https://example.org",429,"slow",{"Retry-After":"7"},io.BytesIO(b"retry"))
        with patch.object(ai, "_send", side_effect=[err, {"ok": True}]), patch.object(ai.time, "sleep") as sleep:
            self.assertTrue(ai.post_json("https://example.org",{}, {})["ok"])
            sleep.assert_called_once_with(7.0)
