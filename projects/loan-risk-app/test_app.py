"""Run with: pytest test_app.py. It trains the model first if model.joblib is missing."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("streamlit")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joblib
from streamlit.testing.v1 import AppTest

import loan_model
import train

CALM = {"credit_limit": 150_000, "late_now": 0, "late_before": 0, "months_late": 0, "worst_delay": 0,
        "bill": 20_000, "paid": 2_000}
LATE = {**CALM, "credit_limit": 50_000, "late_now": 2, "late_before": 2, "months_late": 4, "worst_delay": 2,
        "bill": 48_000, "paid": 0}


@pytest.fixture(scope="module")
def pack():
    path = HERE / "model.joblib"
    return joblib.load(path) if path.exists() else train.main(path)


def run_page(client):
    page = AppTest.from_file(str(HERE / "app.py"), default_timeout=30).run()
    for name, value in client.items():
        page.number_input(key=name).set_value(value)
    page.button[0].click().run()
    assert not page.exception
    return page


def test_no_personal_columns():
    assert not {"sex", "age", "marriage", "education"} & set(loan_model.FEATURES)


def test_late_client_has_higher_risk(pack):
    assert loan_model.predict_risk(pack, CALM) < pack["cutoff"] < loan_model.predict_risk(pack, LATE)


def test_bad_values_are_refused(pack):
    with pytest.raises(ValueError):
        loan_model.predict_risk(pack, {**CALM, "late_now": 2})


def test_page_calm_client(pack):
    page = run_page(CALM)
    assert page.metric[0].value.endswith("%")
    assert "No reason" in page.subheader[0].value
    assert "Do not use this for real decisions" in page.warning[0].value


def test_page_late_client(pack):
    page = run_page(LATE)
    assert "person" in page.subheader[0].value
    assert any("late" in text.value for text in page.markdown)


def test_page_impossible_client(pack):
    page = run_page({**CALM, "late_now": 2})
    assert page.error and not page.metric
