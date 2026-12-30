import pytest
from helpers import check_sql, run_sql

FILE = "having.sql"


def test_q1_big_cities():
    check_sql(__file__, FILE, "Q1", columns=True)
    rows = run_sql(__file__, FILE, "Q1")[1]
    assert len(rows) == 7


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_repeat_customers():
    check_sql(__file__, FILE, "Q2", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_personal_loans():
    check_sql(__file__, FILE, "Q3", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_status_columns():
    check_sql(__file__, FILE, "Q4", ordered=True, columns=True)
    rows = run_sql(__file__, FILE, "Q4")[1]
    assert sum(row[1] + row[2] + row[3] for row in rows) == 2131


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_approval_rate():
    check_sql(__file__, FILE, "Q5", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_bad_loans():
    check_sql(__file__, FILE, "Q6", ordered=True, columns=True)
    rows = run_sql(__file__, FILE, "Q6")[1]
    assert len(rows) == 36


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_rejecting_branches():
    check_sql(__file__, FILE, "Q7", ordered=True, columns=True)
