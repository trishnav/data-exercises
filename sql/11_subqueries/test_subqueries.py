import pytest
from helpers import check_sql, run_sql

FILE = "subqueries.sql"


def test_q1_above_average():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_itanagar_borrowers():
    check_sql(__file__, FILE, "Q2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_no_loan():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_loans_per_borrower():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_against_the_company():
    check_sql(__file__, FILE, "Q5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_biggest_per_branch():
    check_sql(__file__, FILE, "Q6")
    assert len(run_sql(__file__, FILE, "Q6")[1]) == 8
