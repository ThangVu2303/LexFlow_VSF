"""Evidence for registration notices, processing and missing records."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codebase"))
import tools
import report

FORM = """function Join(){
  function join(){ client.auth.signInWithOAuth({provider: 'google'}) }
  return <div><button onClick={join}>Google</button>
    <p>Bằng việc tiếp tục, bạn đồng ý với điều khoản sử dụng.</p>
  </div>
}"""
TRIGGER = """CREATE TRIGGER account_created AFTER INSERT ON auth.users
FOR EACH ROW EXECUTE FUNCTION public.make_profile();"""
SQL = """create function public.make_profile() returns trigger language plpgsql as $fn$
begin
  insert into profiles (uid, contact) values (new.id, new.email);
  return new;
end;
$fn$;"""
FILES = {"Join.tsx": FORM, "001.sql": SQL, "002.sql": TRIGGER}


def check(files):
    ctx = tools.repo_context(files, "auth")
    result = tools.apply_rules(ctx["case"], [], [], ctx["consent"])
    assert "Căn cứ cần đối chiếu" in report.render(result, []) or result["C2"]["can_cu"]
    return result["C2"]


def test_technical_review_preserves_citation_boundary():
    finding = check(FILES)
    assert finding["trang_thai"] == "KICH_HOAT"
    assert not finding["can_cu"] and not finding["muc_phat"]
    assert finding["can_cu_tham_chieu"] == ["Luat91 D9.3", "ND356 D6"]
    assert [(r["file"], r["line"]) for r in finding["bang_chung"]] == [
        ("Join.tsx", 4), ("Join.tsx", 2), ("002.sql", 1), ("001.sql", 3)]


@pytest.mark.parametrize("change", [
    {"002.sql": ""},
    {"001.sql": SQL.replace("new.email", "new.id")},
    {"001.sql": SQL.replace("make_profile", "another")},
    {"003.sql": "drop trigger account_created on auth.users;"},
    {"Join.tsx": FORM.replace("<p>", '<input type="checkbox" name="consent"/><p>')},
    {"Join.tsx": FORM.replace("Bằng việc tiếp tục", "By continuing, you agree to the terms") + "\n",
     "consent.ts": "consentService.record()"},
    {"auth.ts": "function broken("},
    {"service.py": "process(user_id=u.id, purpose='login', legal_basis='contract')"},
])
def test_insufficient_scope_or_other_evidence(change):
    result = check({**FILES, **change})
    assert result["trang_thai"] == "CAN_NGUOI_XAC_NHAN"
    assert not result["muc_phat"]


def test_explicit_signup_without_terms():
    src = FORM.replace("signInWithOAuth", "signUp").replace(FORM.splitlines()[3], "")
    result = check({**FILES, "Join.tsx": src})
    assert result["trang_thai"] == "KICH_HOAT"
    assert "có thông báo điều khoản" not in result["giai_thich"]


def test_prechecked_keeps_priority():
    result = check({**FILES, "Join.tsx": FORM.replace("<p>", '<input type="checkbox" name="consent" defaultChecked/><p>')})
    assert result["trang_thai"] == "KICH_HOAT_NANG"
    assert "ND356 D6.3" in result["can_cu"]

def test_button_inside_provider_map_uses_outer_notice():
    src = FORM.replace('<button onClick={join}>Google</button>',
                       '{providers.map(p => <button onClick={() => join(p)}>{p}</button>)}')
    assert check({**FILES, "Join.tsx": src})["trang_thai"] == "KICH_HOAT"
