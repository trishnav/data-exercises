import pytest
from helpers import check_sql, run_sql

FILE = "window_rankings.sql"


def test_q1_number_the_loans():
    check_sql(__file__, FILE, "Q1", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_target_ranks():
    check_sql(__file__, FILE, "Q2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_rank_in_branch():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_second_loan():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_best_month():
    check_sql(__file__, FILE, "Q5", ordered=True)
    assert len(run_sql(__file__, FILE, "Q5")[1]) == 8


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_top_three():
    check_sql(__file__, FILE, "Q6", ordered=True)
    assert len(run_sql(__file__, FILE, "Q6")[1]) == 24
