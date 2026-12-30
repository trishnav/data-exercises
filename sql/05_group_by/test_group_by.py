import pytest
from helpers import check_sql

FILE = "group_by.sql"


def test_q1_total_lent():
    check_sql(__file__, FILE, "Q1", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_channels():
    check_sql(__file__, FILE, "Q2", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_income():
    check_sql(__file__, FILE, "Q3", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_missing_scores():
    check_sql(__file__, FILE, "Q4", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_products():
    check_sql(__file__, FILE, "Q5", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_branch_product():
    check_sql(__file__, FILE, "Q6", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_still_out():
    check_sql(__file__, FILE, "Q7", ordered=True, columns=True)
