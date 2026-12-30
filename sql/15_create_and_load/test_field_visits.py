import pytest
import sqlite3
from pathlib import Path

from helpers import load, read_queries

HERE = Path(__file__).resolve().parent
FILE = HERE / "field_visits.sql"
EXERCISE = HERE.parent if HERE.name == "solution" else HERE


def build(last):
    """Make an empty database in memory and run your statements Q1 up to Q<last>."""
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA foreign_keys = ON")
    statements = read_queries(FILE)
    for number in range(1, last + 1):
        label = f"Q{number}"
        sql = statements.get(label, "")
        assert sql, f"{label} is empty. Write your statement under the `-- {label}` line in field_visits.sql."
        try:
            con.execute(sql)
        except (sqlite3.Error, sqlite3.Warning) as err:
            raise AssertionError(f"{label} did not run. The database said: {err}") from None
    return con


def columns(con, table):
    """The columns of a table as (name, type) pairs."""
    return [(row[1], row[2].upper()) for row in con.execute(f"PRAGMA table_info({table})")]


def load_all():
    """Statements Q1 to Q6, then the CSV."""
    con = build(6)
    script = load(__file__, "load_csv")
    assert script.INSERT_VISIT.strip(), "Q7: INSERT_VISIT in load_csv.py is still empty."
    try:
        script.load_visits(con, EXERCISE / "visits.csv")
    except (sqlite3.Error, sqlite3.Warning) as err:
        raise AssertionError(f"Q7: the load did not work. The database said: {err}") from None
    return con


def test_q1_officers_table():
    con = build(1)
    info = list(con.execute("PRAGMA table_info(officers)"))
    assert info, "Q1: there is no table called officers."
    assert columns(con, "officers") == [("officer_id", "INTEGER"), ("officer_name", "TEXT"), ("branch_id", "INTEGER")]
    assert info[0][5] == 1, "Q1: officer_id should be the primary key."
    assert info[1][3] == 1, "Q1: officer_name should be NOT NULL."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_visits_table():
    con = build(2)
    info = list(con.execute("PRAGMA table_info(visits)"))
    assert info, "Q2: there is no table called visits."
    assert columns(con, "visits") == [
        ("visit_id", "INTEGER"),
        ("officer_id", "INTEGER"),
        ("loan_id", "INTEGER"),
        ("visited_on", "TEXT"),
        ("amount_collected", "INTEGER"),
    ]
    assert info[0][5] == 1, "Q2: visit_id should be the primary key."
    keys = [(row[2].lower(), row[3].lower()) for row in con.execute("PRAGMA foreign_key_list(visits)")]
    assert keys == [("officers", "officer_id")], "Q2: officer_id should be a foreign key that points at officers."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_insert_officers():
    rows = build(3).execute("SELECT * FROM officers ORDER BY officer_id").fetchall()
    assert rows == [(1, "Bhaskar Kalita", 1), (2, "Rimi Das", 2), (3, "Tapan Boro", 4)]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_insert_visits():
    rows = build(4).execute("SELECT * FROM visits ORDER BY visit_id").fetchall()
    assert rows == [(1, 1, 18, "2026-10-01", 500), (2, 3, 999, "2026-10-01", 9999)]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_update_one_officer():
    rows = build(5).execute("SELECT officer_id, branch_id FROM officers ORDER BY officer_id").fetchall()
    assert rows != [(1, 3), (2, 3), (3, 3)], "Q5: every officer moved to branch 3. Is the WHERE missing?"
    assert rows == [(1, 1), (2, 3), (3, 4)]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_delete_one_visit():
    rows = build(6).execute("SELECT visit_id FROM visits").fetchall()
    assert rows, "Q6: every visit is gone. Is the WHERE missing?"
    assert rows == [(1,)]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_load_the_csv():
    con = load_all()
    assert con.execute("SELECT COUNT(*), SUM(amount_collected) FROM visits").fetchone() == (9, 16700)
    assert con.execute("SELECT * FROM visits WHERE visit_id = 108").fetchone() == (108, 2, 562, "2026-10-15", 3750)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_collected_per_officer():
    con = load_all()
    sql = read_queries(FILE).get("Q8", "")
    assert sql, "Q8 is empty. Write your query under the `-- Q8` line in field_visits.sql."
    cur = con.execute(sql)
    assert [c[0].lower() for c in cur.description] == ["officer_name", "visits", "collected"]
    assert cur.fetchall() == [("Rimi Das", 4, 9750), ("Bhaskar Kalita", 5, 6950), ("Tapan Boro", 0, 0)]
