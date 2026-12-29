"""V9 regression and negative controls, no external services."""
from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo_run
import classify
import rules
import tools
import verify


def scan(code):
    return tools._context({}, {"app.tsx":code}, [], entries={"app.tsx"})["sinks"]


def decision(code):
    return rules.evaluate_c1(tools.verify_paths(scan(code), [], "rule"))


@pytest.mark.parametrize("event", ["onClick={send}", "onSubmit={()=>send()}"])
def test_jsx_form(event):
    src = """
    export function Form() {
      const [draft, setDraft] = useState("");
      function send(){ openai.responses.create({input:draft}) }
      function unused(){ fetch("https://unrelated.example", {body:person.email}) }
      return <form EVENT><textarea onChange={e=>setDraft(e.target.value)}/></form>
    }""".replace("EVENT", event)
    assert len(scan(src)) == 1
    assert decision(src)["review_type"] == "legal"
    assert decision(src.replace("input:draft", "input:draft, author:person.email"))["trang_thai"] == "KICH_HOAT"
    assert not scan(src.replace(event, 'title="send"'))


def test_payment_projection():
    src = """const ctx = await auth.getSession();
    stripe.checkout.sessions.create({metadata:{reference:ctx.user.id}})"""
    sink = scan(src)[0]
    assert sink["endpoint"] == "api.stripe.com"
    with patch.object(verify, "call_model", side_effect=AssertionError("unexpected request")):
        assert tools.verify_paths([sink], [], "hybrid")[0]["subject_link"]
    assert decision(src.replace("ctx.user.id", '"fixed"'))["trang_thai"] == "KHONG_KICH_HOAT"
    assert decision(src.replace("ctx.user.id", "mask(ctx.user.id)"))["review_type"] == "technical"
    assert not scan(src.replace("sessions.create", "sessions.list"))


def test_transaction_filter_does_not_send_filter_columns():
    src = """async function send(userId){
    const records = await db.select().from(payments).where(eq(payments.customerId, userId));
    openai.responses.create({prompt:JSON.stringify(records.map(r=>r.balance))})}"""
    assert scan(src)[0]["ast"]["subject_proofs"] == ["balance"]
    assert not scan(src.replace("payments.customerId", "payments.status"))[0]["ast"]["subject_proofs"]
    assert "customerId" not in scan(src)[0]["ast"]["fields"]
    assert not scan(src.replace("r.balance", "r.currency"))[0]["ast"]["subject_proofs"]


def test_scope_and_budget():
    assert rules.evaluate_c1([])["evidence_scope"] == "no_sink"
    paths = [dict(sink={}, xac_nhan=False, unchecked_count=1)]
    finding = rules.evaluate_c1(paths)
    assert finding["review_type"] == "technical" and finding["unchecked_count"] == 1
    paths.append(dict(sink={}, xac_nhan=True, nguon="he_thong"))
    assert rules.evaluate_c1(paths)["trang_thai"] == "KICH_HOAT"


def test_recipient_in_method():
    src = """class Mailer {
      run(input){ const {email}=input; this.deliver(email); }
      deliver(address){ sgMail.send({to:address, text:"Welcome"}) }
    }"""
    assert verify._recipient(scan(src)[0]) == "dong"
    assert verify._recipient(scan(src.replace("this.deliver(email)", "this.deliver(process.env.ADMIN)"))[0]) != "dong"


def test_coordinate_origin():
    src = 'function show(latitude,longitude){fetch(`https://weather.example/?a=${latitude}&b=${longitude}`)}'
    assert decision(src)["review_type"] == "technical"
    assert decision(src.replace("latitude}", "navigator.coords.latitude}"))["trang_thai"] == "KICH_HOAT"


def test_abbreviation_without_context():
    columns = [{"table":t,"column":"so_the"} for t in ("thu_vien","thanh_toan")]
    assert [l["nhom"] for l in classify.classify_rule(columns)] == ["pii_co_ban","tai_chinh"]
    columns = [{"table":"heart_rate","column":"bpm"}, {"table":"music","column":"bpm"}]
    assert [l["nhom"] for l in classify.classify_rule(columns)] == ["suc_khoe","khong_ca_nhan"]


def test_media_requires_database_source():
    src = """const {data:row}=await db.from('call_recordings').select('audio_path').single();
    const {data:blob}=await storage.download(row.audio_path);
    const b64 = Buffer.from(await blob.arrayBuffer()).toString('base64');
    model.generateContent({inlineData:{mimeType:"audio/mp4",data:b64}})"""
    assert scan(src)[0]["ast"]["recording"]
    assert not scan(src.replace("call_recordings","music_tracks"))[0]["ast"]["recording"]
    assert not scan(src.replace("data:b64","data:mask(b64)"))[0]["ast"]["recording"]


def test_explicit_limit_respected(monkeypatch):
    monkeypatch.setenv("DATA_FLOW_MAX_PATHS", "2")
    assert "limit" in scan('fetch("https://api.telegram.org/sendMessage",{body:JSON.stringify({text:user.email})})')[0]["ast"]["flags"]
