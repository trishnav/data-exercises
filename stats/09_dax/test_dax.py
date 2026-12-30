import pytest
from helpers import check_answer


def test_1_loans():
    check_answer(__file__, "1", 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_2_lent_in_tezpur():
    check_answer(__file__, "2", 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_3_average_phone_loan():
    check_answer(__file__, "3", 1)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_4_approval_rate_in_the_app():
    check_answer(__file__, "4", 0.01)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_5_bikes_in_assam():
    check_answer(__file__, "5", 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_6_this_year_so_far():
    check_answer(__file__, "6", 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_7_change_from_previous_month():
    check_answer(__file__, "7", 0.05)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_8_branch_to_visit():
    check_answer(__file__, "8")
