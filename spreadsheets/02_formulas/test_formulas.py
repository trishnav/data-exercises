import pytest
from helpers import check_answer


def test_q1_total_lent():
    check_answer(__file__, "1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_average_loan():
    check_answer(__file__, "2", tolerance=1)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_bike_loans():
    check_answer(__file__, "3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_bike_loans_branch_1():
    check_answer(__file__, "4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_phone_loans_branch_7():
    check_answer(__file__, "5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_loans_since_2026():
    check_answer(__file__, "6")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_more_than_half_left():
    check_answer(__file__, "7")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_personal_outstanding():
    check_answer(__file__, "8", tolerance=0.06)
