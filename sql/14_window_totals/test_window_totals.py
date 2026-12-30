import pytest
from helpers import check_sql, run_sql

FILE = "window_totals.sql"


def test_q1_running_november():
    check_sql(__file__, FILE, "Q1", ordered=True)
    assert run_sql(__file__, FILE, "Q1")[1][-1][3] == 3744000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_share_of_total():
    check_sql(__file__, FILE, "Q2", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_running_year():
    check_sql(__file__, FILE, "Q3", ordered=True)
    assert len(run_sql(__file__, FILE, "Q3")[1]) == 11


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_month_over_month():
    check_sql(__file__, FILE, "Q4", ordered=True)
    assert run_sql(__file__, FILE, "Q4")[1][0][2:] == (None, None)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_three_month_average():
    check_sql(__file__, FILE, "Q5", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_fifty_lakh():
    check_sql(__file__, FILE, "Q6", ordered=True)
