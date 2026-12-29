"""V11 repository integration checks. All examples are synthetic and offline."""
from pathlib import Path
from unittest.mock import patch
import base64
import io
import json
import sys
import zipfile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codebase"))
import ai
import service
import scanner
import tools
from analysis import generic_parser, language_detector
from analysis.evidence_validator import validate_proposal

EXAMPLES = {
    "csharp": "class S { public async Task Go(User input){ var data = new { email = input.Email }; var body = JsonContent.Create(data); await client.PostAsync(\"https://api.example.org\",body); } }",
    "python": "@app.post(\"/api/x\")\ndef handler(req):\n    value = req[\"email\"]\n    requests.post(\"https://api.example.org\", json={\"data\":value})",
    "java": "class C { void send(User user) { String msg=user.getEmail(); restTemplate.postForObject(\"https://example.org\",msg,String.class); } }",
    "php": "<?php $data=$user->email; Http::post('https://api.example.org', ['user'=>$data]);",
    "go": "package demo\nfunc test(c Customer) { body:= c.Email; http.Post(\"https://api.example.org\",\"application/json\",bytes.NewBuffer(body)) }",
    "rust": "fn test(user: User){ client.post(\"https://example.org\").json(&user.email).send(); }",
    "ruby": "Net::HTTP.post(URI(\"https://api.example.org\"), user.email)",
    "elixir": "HTTPoison.post(\"https://api.example.org\", user.email)",
    "lua": "http.post(\"https://api.example.org\",user.email)",
    "kotlin": "fun call() { client.post(\"https://example.org\", user.email) }"
}


def context(files):
    return tools.repo_context(files, "sample")


def result(ctx):
    paths = tools.verify_paths(ctx["sinks"], [], "rule")
    return tools.apply_rules(ctx["case"], [], paths, ctx["consent"])["C1"]


def upload(files, mode="rule"):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, content in files.items():
            z.writestr("sample/" + name, content)
    return service.scan({"che_do": mode, "zip_base64": base64.b64encode(buf.getvalue()).decode()})


@pytest.mark.parametrize("language", EXAMPLES)
def test_equivalent_contact_transfers(language):
    path = "main." + language_detector.EXTENSIONS[language].split()[0]
    ctx = context({path: EXAMPLES[language]})
    sink, = ctx["sinks"]
    assert ctx["coverage"]["methods"] == {"generic": 1}
    assert sink["ir"]["language"] == language
    assert [v.lower() for v in sink["ir"]["fields"]] == ["email"]
    assert sink["ir"]["steps"][-1]["operation"] == "send"
    assert result(ctx)["trang_thai"] == "KICH_HOAT"


def test_local_directory_matches_zip(tmp_path):
    files = {"Services/Chat.cs": EXAMPLES["csharp"], "config/appsettings.json": '{"_comment":"api.anthropic.com"}',
             "bin/Debug/net8.0/appsettings.json": '{"_comment":"api.anthropic.com"}',
             "obj/Chat.cs": EXAMPLES["csharp"], ".env.local": "not_for_model",
             "node_modules/fake/index.js": "ignored", "vendor/sub.py": "ignored",
             "misc.odd": b"\0\1\2", "test.pem": "do_not_read", "main.png": "ignored"}
    for path, value in files.items():
        target = tmp_path / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(value if isinstance(value, bytes) else value.encode())
    local = context(scanner.load_repo(tmp_path))
    scan = upload(files)
    assert local["coverage"] == scan["coverage"]
    assert scan["coverage"]["total"] == len(files)
    assert scan["coverage"]["loaded"] == 2
    assert scan["thong_ke"]["so_loi_goi_ra_ngoai"] == 1
    assert scan["loi_goi_ra_ngoai"][0]["file"] == "Services/Chat.cs"


def test_config_is_not_evidence():
    config = '{"_comment_baseurl":"Rỗng = api.anthropic.com"}'
    scan = upload({"src/MPS.API/appsettings.json": config,
                   "src/MPS.API/bin/Debug/net8.0/appsettings.json": config,
                   "src/MPS.API/Controller.cs": 'class A { void Go(){ /* https://api.anthropic.com */ } }'})
    assert not scan["loi_goi_ra_ngoai"] and not scan["candidates"]
    assert not scanner.find_sinks({"appsettings.json": config})


def test_csharp_entity_and_body():
    ctx = context({"User.cs": """class AppDb : DbContext { public DbSet<User> Users {get;set;} }
        class User {public string Email {get;set;} [NotMapped] public int Test {get;set;} }""",
        "Api.cs": """class Api { async Task Send(User user) {
        var req = new HttpRequestMessage(HttpMethod.Post,"https://api.anthropic.com") {
            Content=JsonContent.Create(user.Email) };
        await client.SendAsync(req); }}"""})
    assert ctx["columns"] == [dict(table="user", column="email", file="User.cs", line=2)]
    assert "Entity Framework" in ctx["coverage"]["frameworks"]
    assert result(ctx)["trang_thai"] == "KICH_HOAT"


def test_unique_binding_across_files():
    ctx = context({"Service.cs": """class Service { async Task Send(string mail) {var data=new { address=mail };
        await httpClient.PostAsJsonAsync("https://api.example.org", data); }}""",
        "Call.cs": "class Controller { void Submit(){ service.Send(user.Email); }} "})
    assert [s["operation"] for s in ctx["sinks"][0]["ir"]["steps"]] == [
        "property", "binding", "parameter_source", "assignment", "payload", "send"]
    assert result(ctx)["trang_thai"] == "KICH_HOAT"


@pytest.mark.parametrize("value", ['"fixed"', '42', 'product.title'])
def test_json_keys_and_unrelated_values_do_not_activate(value):
    src = 'email = user.email\nrequests.post("https://api.example.org", json={"email":' + value + '})'
    assert result(context({"example.py": src}))["trang_thai"] == "KHONG_KICH_HOAT"


@pytest.mark.parametrize("value", ["mask(user.email)", "unknown", "user.email if ok else None"])
def test_ambiguous_values_need_review(value):
    src = 'requests.post("https://api.example.org", json={"id":' + value + '})'
    assert result(context({"example.py": src}))["review_type"] == "technical"


UI = """fetch('/api/send',{method:'POST',body:JSON.stringify({contact:user.email})})"""
BACKENDS = {
    "api.cs": """[Route("api")] class C:ControllerBase{[HttpPost("send")] public async Task Run(Input dto){
        await client.PostAsJsonAsync("https://api.anthropic.com/v1/messages", new { contact=dto.Contact }); }}""",
    "api.py": '''@app.post("/api/send")
def submit(body):
    requests.post("https://api.anthropic.com", json={"text":body["contact"]})''',
    "Api.java": '''class Api { @PostMapping("/api/send") void submit(Input dto){
        restTemplate.postForObject("https://api.example.org", dto.contact, String.class); }}''',
}


@pytest.mark.parametrize("path", BACKENDS)
def test_unique_route_and_key(path):
    def scan(client, **extras):
        return context({"ui.ts": client, path: BACKENDS[path], **extras})
    ctx = scan(UI)
    assert result(ctx)["trang_thai"] == "KICH_HOAT"
    assert ctx["sinks"][0]["ir"]["steps"][0]["file"] == "ui.ts"
    for ui in [UI.replace("/send", "/else"), UI.replace("POST", "PUT"), UI.replace("contact", "unrelated")]:
        assert "email" not in scan(ui)["sinks"][0]["ir"]["fields"]
    assert "email" not in scan(UI, **{"other.ts": UI})["sinks"][0]["ir"]["fields"]


@pytest.mark.parametrize("client,source,backend", [
    ("api_client.py", 'requests.post("/api/send",json={"contact":user.email})', "api.cs"),
    ("Client.cs", 'class S {public async Task Send(User user){await httpClient.PostAsJsonAsync("/api/send", new {contact = user.Email});}}', "api.py")
])
def test_service_to_service(client, source, backend):
    ctx = context({client: source, backend: BACKENDS[backend]})
    assert result(ctx)["trang_thai"] == "KICH_HOAT"
    steps = ctx["sinks"][0]["ir"]["steps"]
    assert steps[0]["file"] == client and steps[-1]["file"] == backend


def test_missing_source_is_visible():
    scan = upload({"appsettings.json": '{"_comment":"api.anthropic.com"}'})
    assert not scan["loi_goi_ra_ngoai"]
    assert service.analyze(scan["session_id"])["ket_qua"]["C1"]["review_type"] == "technical"


def test_unknown_language_review_only_and_redaction():
    files = {"task.internal": 'literal="private literal"\nAPI_KEY="not_for_model"\nREAD user.email INTO contact\nSEND contact TO https://remote.example.org'}
    with patch.object(ai, "call_model", return_value={"text": '{"source":3,"sink":4,"variable":"contact"}'}) as model:
        rule = upload(files)
        assert service.analyze(rule["session_id"])["ket_qua"]["C1"]["review_type"] == "technical"
        hybrid = upload(files, "hybrid")
        model.assert_not_called()
        assert hybrid["coverage"]["methods"] == {"candidate": 1}
        assert not hybrid["loi_goi_ra_ngoai"]
        preview = hybrid["se_gui_ra_ngoai"]["model_kiem_chung"]["doan_code"][0]["text"]
        assert "not_for_model" not in preview and "private literal" not in preview
        finding = service.analyze(hybrid["session_id"])["ket_qua"]["C1"]
        assert model.call_count == 1 and model.call_args.args[1] == preview
        assert finding["review_type"] == "technical"
        assert len(finding["bang_chung"][0]["doan_ma"]) == 2


def test_unverified_claims_are_rejected():
    rows = [dict(line=1, text="READ email INTO x1"), dict(line=2, text="SEND x1")]
    for proposal in [None, {}, {"source": 7, "sink": 2, "variable": "x1"},
                     {"source": 1, "sink": 2, "variable": "unrelated"}]:
        assert not validate_proposal(proposal, rows, 2)


def test_language_without_parser_is_visible():
    ctx = context({"custom.xyz": "PROCEDURE FLOW"})
    assert ctx["coverage"]["gaps"] == 1
    assert result(ctx)["review_type"] == "technical"
    with patch.object(generic_parser, "grammar", side_effect=ImportError):
        assert context({"sample.py": 'x = 1'})["coverage"]["methods"] == {"unsupported": 1}


def test_constructing_a_request_alone_is_not_a_transfer():
    make = 'req = urllib.request.Request("https://api.example.org", data=user.email)'
    assert not context({"request.py": make})["sinks"]
    sent = context({"request.py": make + "\nurllib.request.urlopen(req)"})
    assert result(sent)["trang_thai"] == "KICH_HOAT"
    assert not context({"client.rs": EXAMPLES["rust"].replace(".send()", "")})["sinks"]


def test_broken_jsx_does_not_hide_another_language():
    ctx = context({"view.jsx": "function Example(){ return <form>{render()", "job.py": EXAMPLES["python"]})
    assert ctx["coverage"]["methods"]["regex"] == 1
    assert result(ctx)["trang_thai"] == "KICH_HOAT"
