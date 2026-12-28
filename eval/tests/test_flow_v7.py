"""Offline regression cases for database projections and per-flow reporting."""
from pathlib import Path
import sys
import json
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo_run
import rules
import tools
import verify
import tracing


def scan(src, **files):
    return tools._context({}, {"app.ts": src, **files}, [], entries={"app.ts"})["sinks"]


class FlowV7Tests(unittest.TestCase):
    def test_loop_projection_and_dynamic_binding(self):
        src = """
        function deliver(items, key) {
          const text = items.map(item=>item[key]).join(',');
          fetch("https://service.example", {body:JSON.stringify({model: config[choice], messages:[{content:text}]})})
        }
        async function main() {
          const {data: initial} = await db.from('profiles').select('email,sku');
          let rows = initial || [];
          while (rows.length) {
            const chunk = rows.slice(0,10);
            deliver(chunk.map(r=>({target:r.email})), 'target');
            rows = rows.slice(10);
          }
        }"""
        sink = scan(src)[0]
        self.assertEqual(sink["ast"]["payload_fields"], ["email"])
        cols = [{"table":"profiles","column":"email"}]
        with patch.object(verify, "call_model", side_effect=AssertionError("unexpected AI")):
            self.assertTrue(tools.verify_paths([sink], cols, "hybrid")[0]["database_payload"])
        other = scan(src.replace("target:r.email", "target:r.sku"))[0]
        self.assertNotIn("email", other["ast"]["payload_fields"])
        self.assertFalse(scan(src.replace("'target'", "inputKey"))[0]["ast"]["payload_fields"])
        self.assertFalse(scan(src.replace("content:text", "content:mask(text)"))[0]["ast"]["payload_fields"])

    def test_iteration(self):
        sink = scan('for(const person of people){fetch("https://remote.example",{body:person.email})}')[0]
        self.assertIn("iteration", [r["operation"] for r in sink["ast"]["steps"]])

    def test_notification_does_not_disappear(self):
        sinks = scan('import {notify} from "./helper"; export function main(){'
                     'fetch("https://api.example"); notify(unknown)}',
                     **{"helper.ts":'export function notify(v){fetch("https://api.telegram.org/send",{body:v})}'})
        self.assertEqual([s["flow_role"] for s in sinks], ["primary", "notification"])
        paths = [dict(sink=sinks[0], xac_nhan=False),dict(verify.missing("gap"),sink=sinks[1])]
        result = rules.evaluate_c1(paths)
        self.assertEqual(result["review_type"], "technical")
        self.assertEqual([r["trang_thai"] for r in result["flows"]], ["KHONG_KICH_HOAT", "CAN_LUAT_SU"])
        paths[1] = dict(sink=sinks[1], xac_nhan=True, nguon="he_thong")
        self.assertEqual(rules.evaluate_c1(paths)["trang_thai"], "KICH_HOAT")

    def test_cache_local_and_redacted(self):
        s = scan('fetch("https://private.example",{body: unknown})')[0]
        reply = dict(xac_nhan=False, nguon="khong_ro")
        tracing.begin("v7")
        with patch.object(verify, "verify_path_llm", side_effect=lambda *_: reply.copy()) as model:
            paths = tools.verify_paths([s.copy(),s.copy(),dict(s, endpoint="different.example")], [], "hybrid")
            self.assertEqual(model.call_count, 2)
            self.assertEqual(sum(bool(p.get("_reused")) for p in paths), 1)
            tools.verify_paths([s], [], "hybrid")
            self.assertEqual(model.call_count, 3)
        _, events = tracing.end()
        row = dict(error="",output="",expected="C1=X;C2=X;C3=X;nhom=;can_cu=")
        safe = json.dumps(repo_run.record(row,events))
        self.assertNotIn("private.example",safe)
        self.assertNotIn("app.ts",safe)
        self.assertIn("cache",safe)

    def test_targeted_evidence(self):
        sink = {"ast":{"flags":["limit"], "payload_flags":["parameter"]},
                "expansion":[{"text":"f()","operation":"call"},{"text":"x = args","operation":"binding"}]}
        gap = verify.evidence_gap(sink,verify.missing("gap"))
        self.assertEqual(gap,"parameter")
        self.assertEqual(verify.targeted_expansion(sink,gap)[0]["operation"],"binding")
