import pytest
import csv

from helpers import DATA, load

LUIT = DATA / "luit"


def read_back(path):
    assert path.exists(), f"Your function did not make the file {path.name}."
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.reader(f))


def test_first_line(tmp_path):
    files = load(__file__, "files")
    assert files.first_line(LUIT / "branches.csv") == "branch_id,branch_name,state,opened_on,monthly_target_lakh"
    note = tmp_path / "note.txt"
    note.write_text("only one line", encoding="utf-8")
    assert files.first_line(note) == "only one line"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_read_rows():
    files = load(__file__, "files")
    rows = files.read_rows(LUIT / "branches.csv")
    assert len(rows) == 8
    assert rows[0]["branch_name"] == "Guwahati"
    assert len(files.read_rows(LUIT / "customers.csv")) == 1803


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_csv_files(tmp_path):
    files = load(__file__, "files")
    for name in ["may.csv", "april.csv", "notes.txt", "june.csv"]:
        (tmp_path / name).write_text("", encoding="utf-8")
    assert files.csv_files(tmp_path) == ["april.csv", "june.csv", "may.csv"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_total_paid_out(tmp_path):
    files = load(__file__, "files")
    small = tmp_path / "small.csv"
    small.write_text(
        'Description,Paid Out,Paid In,Status\nA,₹148.00,,SUCCESS\nB,"1,132.00",,SUCCESS\nC,356.00,,FAILED\nD,,500,SUCCESS\n',
        encoding="utf-8",
    )
    assert files.total_paid_out(small) == 1280.0
    assert files.total_paid_out(DATA / "upi" / "upi_statement.csv") == 296924.0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_write_rows(tmp_path):
    files = load(__file__, "files")
    out = tmp_path / "out.csv"
    files.write_rows(out, [{"shop": "Zomato", "amount": 327}, {"shop": "Big Bazaar, Guwahati", "amount": 695}])
    assert read_back(out) == [["shop", "amount"], ["Zomato", "327"], ["Big Bazaar, Guwahati", "695"]]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_branch_report(tmp_path):
    files = load(__file__, "files")
    out = tmp_path / "report.csv"
    files.branch_report(LUIT / "applications.csv", out)
    rows = read_back(out)
    assert rows[0] == ["branch_id", "applications", "approved"]
    assert [row[0] for row in rows[1:]] == ["1", "2", "3", "4", "5", "6", "7", "8"]
    assert rows[1] == ["1", "628", "396"]
    assert rows[8] == ["8", "26", "17"]
    assert sum(int(row[1]) for row in rows[1:]) == 2131
    assert sum(int(row[2]) for row in rows[1:]) == 1369
