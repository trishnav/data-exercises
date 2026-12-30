"""Load visits.csv into a SQLite database. You only need to change INSERT_VISIT."""
import csv
import re
import sqlite3
from pathlib import Path

# Q7: write the INSERT statement between the quotes, with a ? for each value.
INSERT_VISIT = """
INSERT INTO visits (visit_id, officer_id, loan_id, visited_on, amount_collected)
VALUES (?, ?, ?, ?, ?)
"""


def load_visits(con, csv_path):
    """Read the CSV and put every row into the visits table."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip the header line
        con.executemany(INSERT_VISIT, reader)
    con.commit()


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    db_file = here / "field_visits.db"
    db_file.unlink(missing_ok=True)  # start fresh every time
    con = sqlite3.connect(db_file)
    con.execute("PRAGMA foreign_keys = ON")
    sql = (here / "field_visits.sql").read_text(encoding="utf-8")
    con.executescript(re.split(r"(?m)^-- Q7", sql)[0])  # your statements Q1 to Q6
    load_visits(con, here.parent / "visits.csv")
    print("Visits in the table:", con.execute("SELECT COUNT(*) FROM visits").fetchone()[0])
    con.close()
