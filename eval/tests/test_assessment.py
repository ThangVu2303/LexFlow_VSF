"""Guided assessment is separate from technical findings and model inference."""
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codebase"))
import assessment
import service

NOW = date(2026, 10, 15)


@pytest.fixture
def scanned():
    sid = service.scan({"demo_repo": "repo_b", "che_do": "rule"})["session_id"]
    service.analyze(sid)
    return sid


def body(**changes):
    answers = dict(transfer="yes", owner="client", purpose="service", scope="required",
                   first="2026-01-01", filed="no", basis="consent", choice="yes",
                   record="no", processing="no")
    answers.update(changes)
    return dict(answers=answers, loai_hinh="doanh_nghiep_lon", so_chu_the_luy_ke=200)


@pytest.mark.parametrize("days, expected", [(59, "warning"), (60, "warning"), (61, "alert")])
def test_threshold(days, expected):
    a = body(first=NOW - timedelta(days=days))["answers"]
    assert assessment.transfer(a, NOW)["tone"] == expected


@pytest.mark.parametrize("updates", [dict(first=""), dict(scope="unknown"), dict(filed="unknown"),
                                      dict(filed="yes"), dict(scope="exempt"), dict(transfer="unknown")])
def test_no_unproven_violation(scanned, updates):
    result = service.assess(scanned, body(**updates))
    assert result["assessment"]["items"]["C1"]["tone"] != "alert"


def test_edits_remove_hidden_answers(scanned, monkeypatch):
    monkeypatch.setattr(service, "verify_paths", lambda *_: pytest.fail("unexpected model pass"))
    initial = service.assess(scanned, body())
    assert initial["assessment"]["items"]["C2"]["tone"] == "alert"
    assert initial["result"]["ket_qua"]["C3"]["trang_thai"] == "KHONG_THUOC_DIEN_MIEN"
    changed = body(transfer="test", first="bad", basis="other")
    changed.update(loai_hinh="khong_ro", so_chu_the_luy_ke=None)
    result = service.assess(scanned, changed)
    assert result["result"]["su_dung"]["so_lan_goi_model"] == 0
    assert result["result"]["ket_qua"]["C3"]["trang_thai"] == "CAN_NGUOI_XAC_NHAN"
    assert result["assessment"]["items"]["C1"]["tone"] == "neutral"
    assert result["assessment"]["items"]["C2"]["tone"] == "warning"
    assert len(result["assessment"]["answers"]) == 5


@pytest.mark.parametrize("values", [dict(first="2999-12-01"), dict(first="bad"),
                                     dict(record=[]), dict(basis=None), dict(transfer="invalid")])
def test_invalid_input_does_not_change_business(scanned, values):
    before = service.analyze(scanned)["business"]
    with pytest.raises(service.ServiceError):
        service.assess(scanned, body(**values))
    assert service.analyze(scanned)["business"] == before


def test_requires_scan_analysis():
    sid = service.scan({"demo_repo": "repo_c", "che_do": "rule"})["session_id"]
    with pytest.raises(service.ServiceError):
        service.assess(sid, body())
