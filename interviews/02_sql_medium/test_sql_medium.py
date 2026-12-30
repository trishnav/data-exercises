import pytest
from helpers import check_sql, run_sql

FILE = "sql_medium.sql"


def test_q1_second_per_group():
    check_sql(__file__, FILE, "Q1", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_top_two_cities():
    check_sql(__file__, FILE, "Q2", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_newest_application():
    check_sql(__file__, FILE, "Q3", columns=True)
    assert sum(row[1] for row in run_sql(__file__, FILE, "Q3")[1]) == 1803, "Every customer should be counted exactly once"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_month_over_month():
    check_sql(__file__, FILE, "Q4", ordered=True, columns=True)
    assert run_sql(__file__, FILE, "Q4")[1][0][1] == 93, "January 2026 had 93 applications"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_quiet_borrowers():
    check_sql(__file__, FILE, "Q5", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_cash_out():
    assert run_sql(__file__, FILE, "Q6")[1][0] == ("2025-01", 3480000, 0, 3480000), "Check the first month: January 2025"
    check_sql(__file__, FILE, "Q6", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_three_missed():
    check_sql(__file__, FILE, "Q7", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_running_share():
    check_sql(__file__, FILE, "Q8", ordered=True, columns=True)
    assert run_sql(__file__, FILE, "Q8")[1][-1][3] == 100, "The last running share should be 100"
