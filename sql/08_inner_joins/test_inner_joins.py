import pytest
from helpers import check_sql, run_sql

FILE = "inner_joins.sql"


def test_q1_loans_with_branch():
    check_sql(__file__, FILE, "Q1")
    assert len(run_sql(__file__, FILE, "Q1")[1]) == 1330


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_big_borrowers():
    check_sql(__file__, FILE, "Q2", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_branch_totals():
    check_sql(__file__, FILE, "Q3", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_occupations():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_three_tables():
    check_sql(__file__, FILE, "Q5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_days_to_money():
    check_sql(__file__, FILE, "Q6", ordered=True)
