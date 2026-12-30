import pytest
from helpers import check_sql, run_sql

FILE = "filtering.sql"


def test_q1_assam():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_high_income():
    check_sql(__file__, FILE, "Q2")
    rows = run_sql(__file__, FILE, "Q2")[1]
    assert len(rows) == 23


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_app_phone():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_three_cities():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_october_loans():
    check_sql(__file__, FILE, "Q5")
    rows = run_sql(__file__, FILE, "Q5")[1]
    assert len(rows) == 86


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_surname_das():
    check_sql(__file__, FILE, "Q6")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_large_requests():
    check_sql(__file__, FILE, "Q7")
