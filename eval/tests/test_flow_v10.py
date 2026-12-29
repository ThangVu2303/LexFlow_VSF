"""Offline checks for evidence integrity, payload scope and V10 accounting."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import benchmark_100 as bench
import ai
import tools
import verify
from analysis.context import audit


COLUMNS = [{"table": "customer", "column": "email"}]
NEGATIVE = {"text": json.dumps({"xac_nhan": False, "nguon": "khong_ro"})}


def scan(text):
    return tools._context({}, {"app.ts": text}, [], entries={"app.ts"})["sinks"]


def test_all_multifile_assignments_survive():
    cases = [r for r in bench.load() if r["group"] == "nhieu_tep"]
    assert len(cases) == 15
    for case in cases:
        sink, = tools.scan_case(case["input"])["sinks"]
        stages, missing = audit(sink)
        assert not missing, case["id"]
        assert {"source", "binding", "transformation", "payload", "sink"} <= stages.keys()
        assert any(r.endswith("/assignment") for r in stages["payload"])
        assert "const payload" in verify.evidence_text(sink)
        assert verify._validate_quotes(sink, ["const payload", "JSON.stringify(payload)"])


def test_mixed_vs_text_only_on_entire_group():
    counts = {True: 0, False: 0}
    for case in bench.load():
        if case["group"] != "van_ban":
            continue
        ctx = tools.scan_case(case["input"])
        sink, = ctx["sinks"]
        mixed = "row." in case["input"]["code"][0]["text"]
        counts[mixed] += 1
        with patch.object(verify, "call_model", return_value=NEGATIVE) as model:
            result, = tools.verify_paths([sink], ctx["columns"], "hybrid")
        assert bool(result.get("contact_proof")) == mixed, case["id"]
        assert model.called != mixed, case["id"]
    assert counts == {True: 5, False: 5}


def test_same_line_isolation():
    code = ('const title="tiếng Việt"; const payload=row.email; const noise=other.secret; '
            'fetch("https://one.example",{body:payload}); fetch("https://two.example",{body:noise})')
    first, second = scan(code)
    prompt = verify.evidence_text(first)
    assert "const payload=row.email" in prompt
    assert "two.example" not in prompt and "other.secret" not in prompt
    assert "row.email" not in verify.evidence_text(second)
    for item in first["fragments"]:
        assert code.encode()[item["start_byte"]:item["end_byte"]].decode().strip() == item["text"]


def test_omitted_stage_is_not_a_negative(monkeypatch):
    monkeypatch.setenv("EVIDENCE_MAX_FRAGMENTS", "1")
    monkeypatch.setenv("CONTEXT_EXPANSION_ENABLED", "true")
    monkeypatch.setenv("AI_SECOND_PASS_ENABLED", "true")
    sink, = scan('const a=row.email; const b=a; fetch("https://api.example",{body:b})')
    assert audit(sink)[1]
    with patch.object(verify, "call_model", return_value=NEGATIVE) as model:
        result = verify.verify_path_llm(dict(sink, expansion=[]), COLUMNS)
        assert result["thieu_bang_chung"] and result["omitted_stages"]
        assert verify.evidence_gap(sink, result) == "incomplete_context"
        assert '"missing":[]' not in model.call_args.args[1]
        result = verify.verify_path_llm(sink, COLUMNS)
        assert result["second_pass"] and result["first_gap"] == "incomplete_context"
        assert not result["omitted_stages"]
        assert '"missing":[]' in model.call_args.args[1]


@pytest.mark.parametrize("expr", ['[draft,row.email].join(" ")', '`${draft} ${row.email}`'])
def test_independent_sources_and_control_flags(expr):
    sink, = scan('function ask(draft,row,k){return generateText({model:models[k],prompt:' + expr + '})}')
    ast = sink["ast"]
    assert "dynamic_key" in ast["control_flags"] and "dynamic_key" not in ast["payload_flags"]
    assert [p["fields"] for p in ast["parts"]] == [["draft"], ["email"]]
    with patch.object(verify, "call_model", side_effect=AssertionError("unnecessary API call")):
        result, = tools.verify_paths([sink], COLUMNS, "hybrid")
    assert result["contact_proof"] and result["truong_ca_nhan"] == ["customer.email"]
    assert not verify.proven_contacts(sink, COLUMNS + [{"table": "staff", "column": "email"}])


@pytest.mark.parametrize("expr", ["draft", "mask(row.email)", "row[k]", "row.email.substring(0,0)",
                                  "row.email ? 'yes' : 'no'", "request.email", "row.email.length", "!!row.email"])
def test_unknown_or_transformed_content_requires_review(expr):
    sink, = scan('function ask(draft,row,k,request){return generateText({prompt:' + expr + '})}')
    assert not verify.proven_contacts(sink, COLUMNS)
    with patch.object(verify, "call_model", return_value=NEGATIVE) as model:
        tools.verify_paths([sink], COLUMNS, "hybrid")
    model.assert_called_once()


def test_mixed_alias_and_shorthand():
    sink, = scan("""function ask(draft,row) {
        const prompt = draft + " / " + row.email;
        generateText({prompt});
    }""")
    assert [p["fields"] for p in sink["ast"]["parts"]] == [["draft"], ["email"]]
    assert verify.proven_contacts(sink, COLUMNS) == ["customer.email"]
    assert "const prompt" in verify.evidence_text(sink)


@pytest.mark.parametrize("fail_at", [1, 2])
def test_resume_retains_attempt_costs_without_raw_data(tmp_path, monkeypatch, fail_at):
    cases = bench.load()[:3]
    monkeypatch.setattr(bench, "HERE", tmp_path)
    monkeypatch.setattr(bench, "load", lambda: cases)
    monkeypatch.setenv("LEXFLOW_MODE", "hybrid")
    monkeypatch.setattr(ai, "MODEL_PROVIDER", "openrouter")
    monkeypatch.setattr(ai, "API_KEY", "dummy")
    monkeypatch.setattr(ai, "MODEL_NAME", "offline")
    monkeypatch.setattr(ai, "MODEL_NAME_VERIFY", "offline")
    monkeypatch.setattr(sys, "argv", ["benchmark_100.py", "--mode", "hybrid"])
    original = bench.run_eval.call_case
    attempts = []

    def call(answer, tracing, case, data):
        attempts.append(case)
        if len(attempts) == fail_at:
            return ({"error": "connection closed", "latency_s": 1},
                    [{"kind": "model", "error": "secret text", "input": data},
                     {"kind": "model", "cost_usd": "0.008", "tokens_in": 1}])
        return original(answer, tracing, case, data)

    monkeypatch.setattr(bench.run_eval, "call_case", call)
    reply = {"choices": [{"message": {"content": "[]"}}],
             "usage": {"prompt_tokens": 10, "completion_tokens": 2, "cost": 0.001}}
    with patch.object(ai, "post_json", return_value=reply) as provider:
        with pytest.raises(SystemExit, match="--resume"):
            bench.main()
        csv, = (tmp_path / "results-100").glob("*.csv")
        sys.argv.extend(["--resume", str(csv)])
        bench.main()
    assert attempts == [c["id"] for c in cases[:fail_at] + cases[fail_at-1:]]
    trace = csv.with_suffix(".jsonl").read_text(encoding="utf8")
    assert "secret text" not in trace and "https://" not in trace and "dummy" not in trace
    summary = json.loads(csv.with_suffix(".json").read_text(encoding="utf8"))
    assert summary["total"] == 3 and summary["failed_cases_retried"] == 1
    assert summary["model_calls"] == provider.call_count + 2
    assert summary["tokens_in"] == 10 * provider.call_count + 1
    assert summary["missing_cost"] == 1 and summary["cost_usd"] is None
    assert float(summary["known_cost_usd"]) == pytest.approx(0.008 + 0.001 * provider.call_count)
    monkeypatch.setattr(ai, "MODEL_NAME_VERIFY", "different")
    with pytest.raises(SystemExit, match="model"):
        bench.main()
