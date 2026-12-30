import pytest
from helpers import check_answer


def test_q1_old_spelling():
    check_answer(__file__, "1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_guwahati_tidy():
    check_answer(__file__, "2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_duplicates_removed():
    check_answer(__file__, "3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_guwahati_customers():
    check_answer(__file__, "4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_missing_scores():
    check_answer(__file__, "5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_yearly_incomes():
    check_answer(__file__, "6")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_average_income():
    check_answer(__file__, "7", tolerance=1)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_march_sales():
    check_answer(__file__, "8")
