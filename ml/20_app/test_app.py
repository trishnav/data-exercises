import pytest
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

from helpers import load

HERE = Path(__file__).resolve().parent
logic = load(__file__, "logic")


def open_page():
    """Run app.py without a browser."""
    sys.path.insert(0, str(HERE))
    sys.modules.pop("logic", None)
    try:
        page = AppTest.from_file(str(HERE / "app.py"), default_timeout=30).run()
    finally:
        sys.path.remove(str(HERE))
    assert not page.exception, f"app.py stopped with an error: {page.exception[0].value}"
    return page


def fill(page, income=25000, emi=5000, past_bounces=0, bounced_last=False):
    page.number_input(key="income").set_value(income)
    page.number_input(key="emi").set_value(emi)
    page.number_input(key="past_bounces").set_value(past_bounces)
    page.checkbox(key="bounced_last").set_value(bounced_last)
    sys.path.insert(0, str(HERE))
    try:
        page.button(key="go").click().run()
    finally:
        sys.path.remove(str(HERE))
    assert not page.exception, f"app.py stopped with an error: {page.exception[0].value}"
    return page


def test_q1_make_row():
    row = logic.make_row(2, True, 20000, 5000)
    assert row is not None, "make_row() returned nothing. Replace `pass` with your code and return the table."
    assert list(row.columns) == logic.FEATURES and len(row) == 1
    assert row.iloc[0].tolist() == [2, 1, 0.25], "emi_to_income is the EMI divided by the income."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_find_problem():
    assert logic.find_problem(0, False, 25000, 5000) == "", "Good values give an empty string."
    assert logic.find_problem(0, False, 0, 5000) == "The income must be more than 0."
    assert logic.find_problem(0, False, 25000, 0) == "The EMI must be more than 0."
    assert logic.find_problem(0, True, 25000, 5000) == "The last payment bounced, so there is at least 1 past bounce."
    assert logic.find_problem(1, True, 25000, 5000) == ""


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_risk_percent():
    model = logic.train_model(logic.load_emis())
    low = logic.risk_percent(model, logic.make_row(0, False, 40000, 3000))
    high = logic.risk_percent(model, logic.make_row(8, True, 20000, 9000))
    assert low is not None, "risk_percent() returned nothing."
    assert isinstance(low, int), "Return a whole number, such as 12."
    assert 0 <= low < 15 and 40 < high <= 100, "Return percent (12), not a share (0.12)."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_advice():
    assert [logic.advice(p) for p in (0, 14)] == ["Do nothing"] * 2
    assert [logic.advice(p) for p in (15, 29)] == ["Send a reminder"] * 2
    assert [logic.advice(p) for p in (30, 95)] == ["Call the customer before the due date"] * 2


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_cached_model():
    text = (HERE / "app.py").read_text(encoding="utf-8")
    lines = [line.strip() for line in text.splitlines()]
    assert "def get_model():" in lines, "Write a function get_model() in app.py."
    assert lines[lines.index("def get_model():") - 1] == "@st.cache_resource", "Put @st.cache_resource right above it."
    open_page()


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_inputs():
    page = open_page()
    assert page.title and page.title[0].value == "Will the next EMI bounce?"
    assert {box.key for box in page.number_input} == {"income", "emi", "past_bounces"}
    assert [box.key for box in page.checkbox] == ["bounced_last"]
    assert not page.metric, "Show the risk only after the button is pressed."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_answer():
    page = fill(open_page())
    assert len(page.metric) == 1, "Show the risk with st.metric after the button is pressed."
    percent = int(page.metric[0].value.rstrip("%"))
    assert logic.advice(percent) in [text.value for text in page.markdown], "Show the advice with st.write."
    worse = fill(page, income=20000, emi=9000, past_bounces=8, bounced_last=True)
    assert int(worse.metric[0].value.rstrip("%")) > percent


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_error():
    page = fill(open_page(), bounced_last=True)
    assert [e.value for e in page.error] == ["The last payment bounced, so there is at least 1 past bounce."]
    assert not page.metric, "Don't show a risk when the values can't be right."
