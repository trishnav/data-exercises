import pytest
from helpers import check_answer


def test_q1_rejected():
    check_answer(__file__, "1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_dropped_in_app():
    check_answer(__file__, "2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_percent_dropped():
    check_answer(__file__, "3", tolerance=0.06)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_best_month():
    check_answer(__file__, "4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_highest_average():
    check_answer(__file__, "5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_highest_rejection_rate():
    check_answer(__file__, "6", tolerance=0.06)
