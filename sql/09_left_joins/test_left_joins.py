import pytest
from helpers import check_sql, run_sql

FILE = "left_joins.sql"


def test_q1_all_applications():
    check_sql(__file__, FILE, "Q1")
    assert len(run_sql(__file__, FILE, "Q1")[1]) == 2131


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_approved_no_loan():
    check_sql(__file__, FILE, "Q2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_no_emi_yet():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_october_loans():
    check_sql(__file__, FILE, "Q4", ordered=True)
    assert len(run_sql(__file__, FILE, "Q4")[1]) == 8


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_never_got_a_loan():
    check_sql(__file__, FILE, "Q5", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_below_target():
    check_sql(__file__, FILE, "Q6")
