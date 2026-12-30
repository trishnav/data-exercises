import pytest
import sqlite3
from pathlib import Path

from helpers import check_answer, check_sql, connect, read_queries, run_sql

FILE = "dialects.sql"
SLOW_QUERY = "SELECT * FROM emis WHERE loan_id = 100"


def plan(con):
    return " ".join(row[3] for row in con.execute("EXPLAIN QUERY PLAN " + SLOW_QUERY))


def test_q1_ilike():
    check_sql(__file__, FILE, "Q1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_months():
    check_sql(__file__, FILE, "Q2", ordered=True, columns=True)
    assert sum(row[1] for row in run_sql(__file__, FILE, "Q2")[1]) == 1330


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_days_late():
    check_sql(__file__, FILE, "Q3", ordered=True, columns=True)
    assert len(run_sql(__file__, FILE, "Q3")[1]) == 10


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_percentage():
    check_sql(__file__, FILE, "Q4", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_index():
    statement = read_queries(Path(__file__).resolve().parent / FILE).get("Q5", "")
    assert statement, "Q5 is empty. Write your statement under the `-- Q5` line in dialects.sql."
    copy = sqlite3.connect(":memory:")
    with connect() as original:
        original.backup(copy)
    assert plan(copy).startswith("SCAN")
    try:
        copy.execute(statement)
    except sqlite3.Error as err:
        raise AssertionError(f"Q5 did not run. The database said: {err}") from None
    after = plan(copy)
    assert "emis_loan_id" in after, f"Q5: the query still does not use your index. The plan says: {after}"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_whole_numbers():
    check_answer(__file__, 6, 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_like():
    check_answer(__file__, 7, 0)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_plan():
    check_answer(__file__, 8)
