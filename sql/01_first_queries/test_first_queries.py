import pytest
from helpers import check_sql, run_sql

FILE = "first_queries.sql"


def test_q1_all_branches():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_name_and_state():
    check_sql(__file__, FILE, "Q2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_customers():
    check_sql(__file__, FILE, "Q3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_count():
    check_sql(__file__, FILE, "Q4", columns=True)
    assert run_sql(__file__, FILE, "Q4")[1] == [(1803,)]
