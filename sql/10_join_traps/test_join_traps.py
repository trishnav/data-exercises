import pytest
from helpers import check_sql, run_sql

FILE = "join_traps.sql"


def test_q1_count_the_rows():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_one_row_per_loan():
    check_sql(__file__, FILE, "Q2")
    assert len(run_sql(__file__, FILE, "Q2")[1]) == 1244


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_safe_total():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_applications_and_loans():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_lent_and_received():
    check_sql(__file__, FILE, "Q5", ordered=True)
    assert sum(row[1] for row in run_sql(__file__, FILE, "Q5")[1]) == 86002000, "All the branches together lent 86,002,000"
