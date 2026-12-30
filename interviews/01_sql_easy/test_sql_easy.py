import pytest
from helpers import check_sql, run_sql

FILE = "sql_easy.sql"


def test_q1_phone_loans():
    check_sql(__file__, FILE, "Q1", columns=True)
    assert run_sql(__file__, FILE, "Q1")[1] == [(142,)]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_second_highest():
    check_sql(__file__, FILE, "Q2", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_possible_duplicates():
    check_sql(__file__, FILE, "Q3", columns=True)
    rows = run_sql(__file__, FILE, "Q3")[1]
    assert ("Ananya Gogoi", "Guwahati", 3) in rows, "Ananya Gogoi in Guwahati should appear 3 times"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_loan_lengths():
    check_sql(__file__, FILE, "Q4", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_dropped():
    check_sql(__file__, FILE, "Q5", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_other_state():
    check_sql(__file__, FILE, "Q6", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_no_branch():
    check_sql(__file__, FILE, "Q7", ordered=True, columns=True)
    assert run_sql(__file__, FILE, "Q7")[1][0] == ("Nalbari", 95)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_asked_and_lent():
    check_sql(__file__, FILE, "Q8", ordered=True, columns=True)
