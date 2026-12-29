"""Offline, synthetic equivalence tests for the shared analysis."""
from pathlib import Path
from unittest.mock import patch
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codebase"))
import ai
import service
import tools
from analysis import ai_extractor


def context(files):
    return tools.repo_context(files, "sample")


def findings(ctx):
    labels = tools.classify_columns(ctx["columns"], "", "rule")
    return tools.apply_rules(ctx["case"], labels, tools.verify_paths(ctx["sinks"], [], "rule"), ctx["consent"])


EXAMPLES = {
    "js": 'const bag = {}; bag.data = user.email; axios.post("https://example.org", bag);',
    "ts": 'const bag = {}; bag.data = user.email; fetch("https://example.org", {method:"POST", body:JSON.stringify(bag)});',
    "go": 'package test\nfunc f() { bag:= Body{};bag.Data = user.Email; http.Post("https://example.org","text/plain",bag) }',
    "cs": 'class S { void Run(){ var bag = new Body(); bag.Data = user.Email; http.PostAsJsonAsync("https://example.org",bag); }}',
    "java": 'class S { void run(){ Body bag = new Body(); bag.data=user.email; restTemplate.postForObject("https://example.org",bag,String.class); }}',
    "py": 'bag={}\nbag["data"]=user.email\nrequests.post("https://example.org",json=bag)',
    "php": "<?php $bag=[]; $bag['data']=$user->email; Http::post('https://example.org', $bag);",
    "rb": "bag={}\nbag['data']=user.email\nNet::HTTP.post(URI('https://example.org'), bag)",
    "rs": 'fn run() { let mut bag = Body::new(); bag.data = user.email; client.post("https://example.org").json(&bag).send(); }',
    "kt": 'fun run() { val bag = Body(); bag.data = user.email; client.post("https://example.org", bag) }',
    "lua": 'local bag = {}\nbag.data = user.email\nhttp.post("https://example.org",bag)',
}


@pytest.mark.parametrize("ext", EXAMPLES)
def test_member_values(ext):
    ctx = context({"main." + ext: EXAMPLES[ext]})
    sink, = ctx["sinks"]
    assert [v.lower() for v in sink["ir"]["fields"]] == ["email"]
    assert "property_write" in [r["operation"] for r in sink["ir"]["steps"]]
    assert findings(ctx)["C1"]["trang_thai"] == "KICH_HOAT"


@pytest.mark.parametrize("ext", EXAMPLES)
def test_unrelated_member(ext):
    src = EXAMPLES[ext].replace("user.email", "catalog.title").replace("user.Email", "catalog.Title").replace("user->email", "catalog->title")
    ctx = context({"main." + ext: src})
    assert findings(ctx)["C1"]["trang_thai"] == "KHONG_KICH_HOAT"


def test_reassignment_scope_and_branch():
    src = """def unused():
    body={}
    body.id=user.email
def run():
    body={}
    body.id=user.phone
    body.id=product.nameTag
    requests.post("https://example.org", json=body)
    body.id=user.email"""
    for branch in ("", "if enabled:\n        "):
        ctx = context({"client.py": src.replace("body.id=product", branch + "body.id=product")})
        sink, = ctx["sinks"]
        assert "email" not in sink["ir"]["fields"]
        if branch:
            assert "conditional_write" in sink["ir"]["gaps"]
            assert findings(ctx)["C1"]["review_type"] == "technical"
        else:
            assert sink["ir"]["fields"] == ["nameTag"]


def test_typed_dispatch_and_ambiguous_registrations():
    files = {"Thing.cs": 'class Sender: ISender { void Send(string v){ http.PostAsync("https://example.org",v); }}',
             "Main.cs": 'class Main {ISender box; void Run(){ box.Send(user.Email); } void Init(){services.AddScoped<ISender, Sender>();}}',
             "tests/Init.cs": "class Tests { void Init(){ services.AddScoped<ISender, Fake>(); }}"}
    sink, = context(files)["sinks"]
    assert "Email" in sink["ir"]["fields"]
    assert any(step["operation"] == "implementation" for step in sink["ir"]["steps"])
    files["Provider.cs"] = files.pop("tests/Init.cs")
    assert "parameter" in context(files)["sinks"][0]["ir"]["gaps"]


def test_multifile_upload_with_callback_and_runtime_override():
    files = {
        "Controller.cs": '''[Route("api")] class Controller {
            IWorker worker;
            [HttpPost("passport")] void Run(IFormFile photo){
                var stream = photo.OpenReadStream();
                worker.Process(stream);
            }
            void Setup(){ services.AddScoped<IWorker, Router>(); }
        }''',
        "Router.cs": '''class Router : IWorker {
            Worker service;
            void Process(Stream data) => Dispatch(data, (w,s) => w.Process(s));
            void Dispatch(Stream input, Action<IWorker, Stream> cb) {
                var buffer = new MemoryStream();
                input.CopyTo(buffer);
                cb(service, new MemoryStream(buffer.ToArray()));
            }
        }''',
        "Worker.cs": '''class Worker : IWorker {
            HttpClient http;
            UploadOptions settings;
            Worker(){ http.BaseAddress = new Uri(settings.BaseUrl); }
            void Process(Stream data) {
                var req = new HttpRequestMessage(HttpMethod.Post, "/images");
                req.Content = JsonContent.Create(Convert.ToBase64String(data.ToArray()));
                http.SendAsync(req);
            }
        }''',
        "appsettings.json": '{"Upload":{"BaseUrl":"https://api.example.org"}}',
        "deploy/.env.example": 'Upload__BaseUrl=https://proxy.example.org',
    }
    ctx = context(files)
    sink, = ctx["sinks"]
    assert sink["endpoint"] == "api.example.org"
    assert "runtime_config" in sink["ir"]["gaps"]
    assert "identity_document" in sink["ir"]["fields"]
    assert {"implementation", "callback_input", "property_write", "payload", "send"} <= {
        row["operation"] for row in sink["ir"]["steps"]}
    result = findings(ctx)
    assert result["C1"]["trang_thai"] == result["C2"]["trang_thai"] == "CAN_NGUOI_XAC_NHAN"
    assert not result["C2"]["muc_phat"]


def test_request_builder_and_internal_sends():
    java = '''class Demo { void run(User u) {
        HttpRequest req=HttpRequest.newBuilder().uri(URI.create("https://example.org"))
            .POST(HttpRequest.BodyPublishers.ofString(u.email)).build();
        client.send(req,handler); }}'''
    sink, = context({"Demo.java": java})["sinks"]
    assert sink["ir"]["fields"] == ["email"] and not sink["ir"]["gaps"]
    assert not context({"Demo.java": java.replace("client.send(req,handler);", "")})["sinks"]
    assert not context({"A.cs": "class A {void Run(){ SendAsync(message, sender); }}",
                        "Dockerfile": "RUN dotnet publish .\nCOPY /app/publish ."})["sinks"]


def test_production_config_ambiguity_and_secret_exclusion():
    src = 'url = os.getenv("REMOTE_URL")\nrequests.post(url,json=user.email)'
    files = {"client.py": src, "service.yaml": "remote:\n  url: https://one.example.org"}
    sink, = context(files)["sinks"]
    assert sink["endpoint"] == "one.example.org" and "runtime_config" in sink["ir"]["gaps"]
    for alt in ["https://two.example.org", "https://user:token@two.example.org"]:
        ctx = context(dict(files, **{"other.properties": "REMOTE_URL=" + alt}))
        assert "endpoint_unknown" in ctx["sinks"][0]["ir"]["gaps"]
        assert "token" not in str(ctx["sinks"])


def test_review_proposal_requires_matching_rows_and_preview():
    src = 'contact = get_value(user.email, "private")\nrequests.post("https://example.org", json=contact)'
    ctx = context({"client.py": src})
    sink, = ctx["sinks"]
    assert ai_extractor.review(sink)
    prompt = service.preview(ctx, "hybrid")["model_kiem_chung"]["doan_code"][0]["text"]
    assert "private" not in prompt
    with patch.object(ai, "call_model", return_value={"text": '{"source":1,"sink":2,"variable":"contact"}'}) as model:
        path, = tools.verify_paths([sink], [], "hybrid")
        assert model.call_args.args[1] == prompt
        assert path["thieu_bang_chung"] and len(path["trich_dan"]) == 2


def test_no_substitution_of_audit_fields_for_consent():
    files = {"schema.sql": "CREATE TABLE employees (id INT, email TEXT, review_note TEXT, created_by_user_id INT);",
             "tests/form.py": "record_consent(user_id=u.id, purpose='ads')"}
    finding = findings(context(files))["C2"]
    assert finding["trang_thai"] == "CAN_NGUOI_XAC_NHAN"
    assert not finding["bang_chung"] and not finding["muc_phat"]


def test_scope_and_revocation():
    src = "record_consent(user_id=u.id, purpose='news')\nprocess(user_id=u.id, purpose='news')"
    assert not context({"app.py": src})["consent"]["scope_review"]
    for bad in (src.replace("record_consent", "withdraw_consent"),
                src.replace("process(user_id=u", "process(user_id=v"),
                src.replace("news", "ads", 1)):
        finding = findings(context({"app.py": bad}))["C2"]
        assert finding["trang_thai"] == "CAN_NGUOI_XAC_NHAN"
        assert finding["bang_chung"][0]["line"] == 2
    declared = "process(user_id=u.id,purpose='payroll',legal_basis='contract')"
    finding = findings(context({"api.py": declared}))["C2"]
    assert finding["declared_bases"] == ["contract"] and not finding["muc_phat"]


@pytest.mark.parametrize(("filename", "src"), [
    ("Main.java", '''class Sender implements Outbound {
        public void submit(String data){ http.post("https://example.org", data); }
    }
    class Main { Outbound api; void run(){ api.submit(user.email); } }'''),
    ("main.py", '''class Sender:
    def submit(self, data):
        requests.post("https://example.org", json=data)
def run(api: Sender):
    api.submit(user.email)'''),
])
def test_typed_calls(filename, src):
    ctx = context({filename: src})
    sink, = ctx["sinks"]
    assert sink["ir"]["fields"] == ["email"]
    assert findings(ctx)["C1"]["trang_thai"] == "KICH_HOAT"


def test_smtp_and_custom_transport_are_distinct():
    ctx = context({"C.cs": """class C {
       QueueClient client;
       void Run(User user) {
         client.SendAsync(user.Email);
         var smtp = new SmtpClient();
         var message = new MailMessage();
         message.To.Add(user.Email);
         smtp.SendAsync(message);
       }
    }"""})
    sink, = ctx["sinks"]
    assert sink["kind"] == "email" and sink["endpoint"] == "SMTP"
    assert "Email" in sink["ir"]["fields"] and "smtp_runtime" in sink["ir"]["gaps"]


def test_native_env_read_matches_generic_repository_configuration():
    src = 'const url=process.env.API_URL; fetch(url,{method:"POST",body:JSON.stringify(user.email)})'
    sink, = context({"app.ts": src, "config.json": '{"API_URL":"https://example.org"}'})["sinks"]
    assert "runtime_config" in sink["ir"]["gaps"] and sink["endpoint"] == "example.org"


def test_duplicate_receiver_types_remain_uncertain():
    src = """class C {
        void Send(string value){ http.PostAsync("https://example.org", value); }
        void Send(Other value){ }
        void Run(){ Send(user.Email); }
    }"""
    sink, = context({"C.cs": src})["sinks"]
    assert "parameter" in sink["ir"]["gaps"] and "Email" not in sink["ir"]["fields"]


def test_endpoint_grouping_keeps_priority_order():
    import rules
    paths = [dict(sink=dict(file=filename, line=1, endpoint=endpoint, ir={"fields": ["identity_document"]}),
                  xac_nhan=True, nguon="khong_ro", thieu_bang_chung="runtime")
             for filename, endpoint in [("identity-a", "a"), ("identity-b", "b"), ("other", "a")]]
    finding = rules.evaluate_c1(paths)
    assert [row["file"] for row in finding["bang_chung"]] == ["identity-a", "identity-b", "other"]
    assert len(finding["flows"]) == 2
