import pytest
from helpers import check_sql, run_sql

FILE = "dates_and_text.sql"


def test_q1_capital_names():
    check_sql(__file__, FILE, "Q1", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_per_month():
    check_sql(__file__, FILE, "Q2", ordered=True, columns=True)
    rows = run_sql(__file__, FILE, "Q2")[1]
    assert len(rows) == 11


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_grace():
    check_sql(__file__, FILE, "Q3", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_decision_days():
    check_sql(__file__, FILE, "Q4", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_first_names():
    check_sql(__file__, FILE, "Q5", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_weekend():
    check_sql(__file__, FILE, "Q6", columns=True)
    rows = run_sql(__file__, FILE, "Q6")[1]
    assert sum(row[1] + row[2] for row in rows) == 2131


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_on_time():
    check_sql(__file__, FILE, "Q7", ordered=True, columns=True)
    rows = run_sql(__file__, FILE, "Q7")[1]
    assert len(rows) == 11
    assert sum(row[1] for row in rows) == 8778
