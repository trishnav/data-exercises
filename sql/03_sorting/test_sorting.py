import pytest
from helpers import check_sql

FILE = "sorting.sql"


def test_q1_oldest_branch():
    check_sql(__file__, FILE, "Q1", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_occupations():
    check_sql(__file__, FILE, "Q2", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_top_income():
    check_sql(__file__, FILE, "Q3", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_places():
    check_sql(__file__, FILE, "Q4", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_newest_loans():
    check_sql(__file__, FILE, "Q5", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_borrowers():
    check_sql(__file__, FILE, "Q6", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_second_list():
    check_sql(__file__, FILE, "Q7", ordered=True)
