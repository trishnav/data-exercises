from helpers import check_sql, run_sql

FILE = "subqueries.sql"


def test_q1_above_average():
    check_sql(__file__, FILE, "Q1")


def test_q2_itanagar_borrowers():
    check_sql(__file__, FILE, "Q2")


def test_q3_no_loan():
    check_sql(__file__, FILE, "Q3")


def test_q4_loans_per_borrower():
    check_sql(__file__, FILE, "Q4")


def test_q5_against_the_company():
    check_sql(__file__, FILE, "Q5")


def test_q6_biggest_per_branch():
    check_sql(__file__, FILE, "Q6")
    assert len(run_sql(__file__, FILE, "Q6")[1]) == 8
