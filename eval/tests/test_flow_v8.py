"""Local V8 regressions. No provider or holdout data required."""
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo_run  # initialize repository imports
import tools
import rules
import verify


def scan(src):
    return tools._context({}, {"app.ts": src}, [], entries={"app.ts"})["sinks"][0]


def test_service_source_and_mixed_subjects():
    code = """
    const raw = (process.env.GOOGLE_SA_JSON || "").trim();
    let account;
    try {account = JSON.parse(raw)} catch {throw Error()}
    fetch("https://oauth2.example/token", {body: JSON.stringify({iss:account.client_email})})
    """
    auth = scan(code)
    assert auth["flow_role"] == "authentication"
    assert auth["ast"]["service_identity"]
    assert "personal" not in tools.rank_sinks([auth], [])[0][3]
    user = scan(code.replace("process.env.GOOGLE_SA_JSON", "request.body"))
    assert not user["ast"]["service_identity"]
    assert "client_email" in user["ast"]["fields"]
    mixed = scan(code.replace("iss:", "sub:user.email,iss:"))
    assert mixed["ast"]["service_identity"]
    assert verify.verify_path_rule(mixed, [])["xac_nhan"]
    fallback = scan(code.replace('|| ""', '|| user.input'))
    assert not fallback["ast"]["service_identity"]


def test_encoding_vs_masking():
    src = """fetch("https://example.org", {body: user.email.replace(/&/g, "&amp;")
    .replace(/</g, "&lt;").replace(/>/g, "&gt;")})"""
    assert not scan(src)["ast"]["flags"]
    assert verify.verify_path_rule(scan(src), [])["xac_nhan"]
    assert "transformation" in scan(src.replace('/&/g', '/.+/g'))["ast"]["flags"]
    b64 = r"""fetch("https://example.org",{body:Buffer.from(user.email).toString("base64")
    .replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "")})"""
    assert not scan(b64)["ast"]["flags"]
    assert "email" in scan(b64)["ast"]["fields"]


def test_message_parts_and_call_verdicts():
    sink = scan("""const text = campaign.spend;
    fetch("https://api.telegram.org/bot/sendMessage",
    {body:JSON.stringify({chat_id:person.id, text})})""")
    parts = sink["ast"]["message_parts"]
    assert parts["text"]["fields"] == ["spend"]
    assert parts["chat_id"]["fields"] == ["id"]
    verdict = rules.evaluate_c1([dict(sink=sink, xac_nhan=True, nguon="he_thong"),
                                 dict(sink=sink, xac_nhan=True, nguon="khong_ro")])
    assert verdict["pending"] == 1
    assert verdict["trang_thai"] == "KICH_HOAT"
    assert verdict["flows"][0]["calls"][1]["review_type"] == "technical"


def test_no_repeat_for_irrelevant_or_duplicate_evidence():
    sink = {"ast":{"flags":["parameter"]}, "snippet":"send(payload)",
            "expansion":[{"operation":"binding","text":"send(payload)"},
                         {"operation":"template","text":"unrelated"}]}
    with patch.object(verify, "_verify_once", return_value=verify.missing("gap")) as model:
        assert verify.verify_path_llm(sink, [])["retry_skipped"] == "no_relevant_evidence"
        model.assert_called_once()
    sink["expansion"].append({"operation":"binding", "text":"payload = profile"})
    assert len(verify.targeted_expansion(sink, "parameter")) == 1


def test_unresolved_reuse_preserves_uncertainty():
    sink = scan('fetch("https://remote.example", {body:unknown})')
    with patch.object(verify, "verify_path_llm", side_effect=lambda *_: verify.missing("gap")) as model:
        paths = tools.verify_paths([sink.copy(), sink.copy(), dict(sink, bindings={"p":"other"})], [], "hybrid")
        assert model.call_count == 2
        assert paths[1]["_reused"]
        assert rules.evaluate_c1(paths)["pending"] == 3
