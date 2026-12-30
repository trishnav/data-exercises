import pytest
from helpers import check_sql

FILE = "ctes.sql"


def test_q1_big_branches():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_how_many_have_two():
    check_sql(__file__, FILE, "Q2", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_channel_funnel():
    check_sql(__file__, FILE, "Q3", ordered=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_first_emi_missed():
    check_sql(__file__, FILE, "Q4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_repeat_borrowers_unpaid():
    check_sql(__file__, FILE, "Q5", ordered=True)
