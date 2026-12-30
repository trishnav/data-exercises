import pytest
from helpers import check_sql, run_sql

FILE = "case_and_null.sql"


def test_q1_repaid():
    check_sql(__file__, FILE, "Q1", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_repaid_percent():
    check_sql(__file__, FILE, "Q2", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_no_score():
    check_sql(__file__, FILE, "Q3")
    rows = run_sql(__file__, FILE, "Q3")[1]
    assert len(rows) == 71


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_decision_date():
    check_sql(__file__, FILE, "Q4", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_score_band():
    check_sql(__file__, FILE, "Q5", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_not_ready():
    check_sql(__file__, FILE, "Q6", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_call_list():
    check_sql(__file__, FILE, "Q7", ordered=True, columns=True)
    rows = run_sql(__file__, FILE, "Q7")[1]
    assert len(rows) == 59
