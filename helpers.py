"""Small helpers used by the tests. You never need to edit this file."""
import csv
import importlib.util
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
LUIT = DATA / "luit" / "luit.db"


def _solution_dir(test_file):
    here = Path(test_file).resolve().parent
    return here if here.name == "solution" else here / "solution"


def load(test_file, name):
    """Import the exercise file `name`.py that sits next to the test."""
    path = Path(test_file).resolve().parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{path.parent.parent.name}_{path.parent.name}_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def connect(db=LUIT):
    """Open a database read-only, so no exercise can damage it."""
    return sqlite3.connect(f"{Path(db).resolve().as_uri()}?mode=ro", uri=True)


def read_queries(path):
    """Split a .sql file into its questions. Each question starts with a line like `-- Q1: ...`"""
    text = Path(path).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^--\s*(Q\d+)\b.*$", text)
    out = {}
    for label, body in zip(parts[1::2], parts[2::2]):
        lines = [line for line in body.splitlines() if not line.strip().startswith("--")]
        out[label] = "\n".join(lines).strip().rstrip(";").strip()
    return out


def run_sql(test_file, name, label, db=LUIT):
    """Run one of your queries and return (column names, rows)."""
    query = read_queries(Path(test_file).resolve().parent / name).get(label, "")
    assert query, f"{label} is empty. Write your query under the `-- {label}` line in {name}."
    with connect(db) as con:
        try:
            cur = con.execute(query)
        except sqlite3.Error as err:
            raise AssertionError(f"{label} did not run. The database said: {err}") from None
        assert cur.description, f"{label} must be a SELECT that returns rows."
        return [c[0] for c in cur.description], cur.fetchall()


def _tidy(value):
    if isinstance(value, float):
        value = round(value, 2)
        return int(value) if value == int(value) else value
    return value


def check_sql(test_file, name, label, ordered=False, columns=False, db=LUIT):
    """Compare your answer with the answer the solution gives.

    ordered: the rows must also be in the right order. columns: the column names must match too.
    """
    cols, rows = run_sql(test_file, name, label, db)
    want_query = read_queries(_solution_dir(test_file) / name)[label]
    with connect(db) as con:
        cur = con.execute(want_query)
        want_cols, want = [c[0] for c in cur.description], cur.fetchall()
    assert len(cols) == len(want_cols), f"{label}: expected {len(want_cols)} columns, got {len(cols)}: {cols}"
    if columns:
        assert [c.lower() for c in cols] == [c.lower() for c in want_cols], f"{label}: columns should be {want_cols}, got {cols}"
    assert len(rows) == len(want), f"{label}: expected {len(want)} rows, got {len(rows)}"
    rows = [tuple(_tidy(v) for v in r) for r in rows]
    want = [tuple(_tidy(v) for v in r) for r in want]
    if not ordered:
        rows, want = sorted(rows, key=repr), sorted(want, key=repr)
    for i, (got, exp) in enumerate(zip(rows, want), 1):
        assert got == exp, f"{label}: row {i} is different. Expected {exp}, got {got}"


def _answers(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return {row["question"].strip(): (row["answer"] or "").strip() for row in csv.DictReader(f)}


def _number(text):
    try:
        return float(re.sub(r"[₹,%\s]", "", text))
    except ValueError:
        return None


def check_answer(test_file, question, tolerance=0.01):
    """Check one row of answers.csv. Numbers may be off by `tolerance`; text ignores capitals."""
    question = str(question)
    got = _answers(Path(test_file).resolve().parent / "answers.csv").get(question, "")
    want = _answers(_solution_dir(test_file) / "answers.csv")[question]
    assert got, f"Question {question} has no answer yet in answers.csv"
    a, b = _number(got), _number(want)
    if b is not None:
        assert a is not None, f"Question {question} needs a number, you wrote {got!r}"
        assert abs(a - b) <= tolerance, f"Question {question}: {got} is not right. Try again."
    else:
        assert got.lower() == want.lower(), f"Question {question}: {got!r} is not right. Try again."
