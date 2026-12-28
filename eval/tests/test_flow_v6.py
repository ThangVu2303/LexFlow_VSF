"""V6 tests use local JS strings and stubbed model replies."""
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo_run
import rules
import tools
import tracing
import verify


def scan(files):
    return tools._context({}, files, [], entries={"app.ts"})["sinks"]


@patch.dict(os.environ, LEXFLOW_ANALYZER="hybrid", AST_ENABLED="true")
class FlowTests(unittest.TestCase):
    def test_scope_barrel_and_callback(self):
        files = {
            "app.ts": 'import * as api from "./barrel"; export function go(){return api.send(user.email)}',
            "barrel.ts": 'export {deliver as send} from "./lib";',
            "lib.ts": 'export function deliver(x){[x].forEach(v=>fetch("https://send.example",{body:v}))}'
                      'export function never(){fetch("https://other.example")}'}
        sinks = scan(files)
        self.assertEqual([s["endpoint"] for s in sinks], ["send.example"])
        self.assertEqual(sinks[0]["ast"]["fields"], ["email"])
        self.assertEqual(len(tools.repo_context(files, "all")["sinks"]), 2)

    def test_two_calls_do_not_share_evidence(self):
        code = ('function send(x){ fetch("https://example.org",{body:x}) }\n'
                'send(person.email);\nsend(product.sku);')
        sinks = scan({"app.ts": code})
        self.assertEqual([s["ast"]["fields"] for s in sinks], [["email"], ["sku"]])
        self.assertNotIn("person.email", verify.evidence_text(sinks[1]))
        self.assertFalse(verify._validate_quotes(sinks[1], ["person.email"]))

    def test_nested_projection(self):
        code = ('const x={data:{price:10,email:user.email},hidden:user.phone};'
                'fetch("https://example.org",{body:x.data.price})')
        self.assertFalse(scan({"app.ts": code})[0]["ast"]["fields"])

    def test_dynamic_import_and_recipient(self):
        files = {"app.ts": 'export async function run(req){const {email}=await req.json();'
                           'const {deliver: send}=await import("./mail");send(email.trim())}',
                 "mail.ts": 'export function deliver(to){fetch("https://api.resend.com/emails",'
                            '{body:JSON.stringify({to:[to],subject:"Hi"})})}'}
        s = scan(files)[0]
        self.assertEqual(verify._recipient(s), "dong")
        self.assertIn("email", s["ast"]["recipient_fields"])
        files["app.ts"] = files["app.ts"].replace("email.trim()", '"admin@example.org"')
        self.assertFalse(scan(files)[0]["ast"]["recipient_fields"])

    def test_branch_and_shadow(self):
        code = ('export async function f(req){let address=""; if(ok){const b=await req.json();'
                'address=b.email} fetch("https://out.example",{body:address})}')
        self.assertIn("email", scan({"app.ts": code})[0]["ast"]["fields"])
        self.assertNotIn("email", scan({"app.ts": code.replace("address=b", "let address=b")})[0]["ast"]["fields"])

    def test_composed_urls(self):
        code = ('const base="https://api.example.org"; function wrap(url){fetch(url)}'
                'wrap(base + "/v1"); fetch(new URL("/path",base));'
                'fetch(`${base}/items/${id}`);fetch(`https://${domain}/x`);fetch("/api/local")')
        self.assertEqual([s["endpoint"] for s in scan({"app.ts": code})], ["api.example.org"] * 3)

    def test_map_filter_join(self):
        code = ('const list=users.filter(u=>u.active).map(u=>u.full_name).join(",");'
                'fetch("https://out.example",{body:JSON.stringify({system:list})})')
        self.assertEqual(scan({"app.ts": code})[0]["ast"]["fields"], ["full_name"])

    def test_ranking_budget_and_safe_trace(self):
        code = "".join('fetch("https://private.example/'+str(i)+'");\n' for i in range(6))
        sinks = scan({"app.ts": code+'fetch("https://private.example",{body:person.email})'})
        tracing.begin("test")
        with patch.object(verify, "verify_path_llm", side_effect=lambda *_: {
                "xac_nhan": False, "nguon":"khong_ro", "second_pass": True}) as model:
            result = tools.verify_paths(sinks, [], "hybrid")
        _, events = tracing.end()
        self.assertEqual(model.call_count, 5)
        self.assertTrue(result[0]["xac_nhan"])
        row = dict(output="", expected="C1=X;C2=X;C3=X;nhom=;can_cu=", error="")
        safe = repo_run.record(row, events)
        decisions = [e for e in safe if e["kind"] == "decision"]
        self.assertEqual(len(decisions), 7)
        self.assertEqual(decisions[-1]["reason"], "budget")
        self.assertNotIn("private.example", json.dumps(safe))
        self.assertNotIn("person.email", json.dumps(safe))

    def test_technical_and_legal_review(self):
        technical = rules.evaluate_c1([verify.missing("gap")])
        self.assertEqual(technical["review_type"], "technical")
        self.assertEqual(technical["can_cu"], [])
        legal = rules.evaluate_c1([dict(xac_nhan=True, nguon="nguoi_dung_tu_nhap")])
        self.assertEqual(legal["review_type"], "legal")
        self.assertTrue(legal["can_cu"])

    def test_call_site_diversity(self):
        code = ('function relay(x){fetch("https://a.example",{body:x})}\n'
                'relay(item.sku);relay(item.price);relay(item.title);\n'
                'fetch("https://b.example",{body:item.price})')
        ranked = tools.rank_sinks(scan({"app.ts": code}), [])
        self.assertEqual({r[2]["endpoint"] for r in ranked[:2]}, {"a.example", "b.example"})
        self.assertNotIn("item.price", verify.evidence_text(ranked[0][2]))

    def test_request_participation(self):
        files = {"app.ts": 'fetch("/api/ask",{body:JSON.stringify({who:user.full_name,ignored:user.phone})})',
                 "app/api/ask/route.ts": 'export async function POST(req){const {who,ignored}=await req.json();'
                                         'fetch("https://ai.example",{body:who})}'}
        sinks = tools._context({}, files, [], entries=set(files))["sinks"]
        self.assertEqual(sinks[0]["requests"][0]["fields"], ["who"])

    def test_profile_must_be_in_request_body(self):
        files = {"app.ts": 'fetch("/api/ask",{headers:{who:user.phone},body:JSON.stringify({who:user.full_name})})',
                 "app/api/ask/route.ts": 'export async function POST(req){const {who}=await req.json();'
                                         'fetch("https://ai.example",{body:`hello ${who}`})}'}
        cols = [{"table":"users", "column":key} for key in ("phone", "full_name")]
        sink = tools._context({}, files, cols, entries=set(files))["sinks"][0]
        self.assertEqual(verify.linked_profile_fields(sink, cols), ["users.full_name"])
        files["app.ts"] = files["app.ts"].replace("user.full_name", '"constant"')
        sink = tools._context({}, files, cols, entries=set(files))["sinks"][0]
        self.assertFalse(verify.linked_profile_fields(sink, cols))
