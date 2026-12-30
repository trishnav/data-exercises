import pytest
import csv

from helpers import LUIT, load


def agrees(function, examples):
    """True if the function gives the expected answer for every example."""
    try:
        return all(function(part, whole) == expected for part, whole, expected in examples)
    except ZeroDivisionError:
        return False


def test_share():
    loans = load(__file__, "loans")
    assert loans.share(370, 655) == 56.5
    assert loans.share(0, 8) == 0
    assert loans.share(5, 0) is None


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_monthly_interest():
    loans = load(__file__, "loans")
    assert loans.monthly_interest(56000, 20) == 933.33
    assert loans.monthly_interest(56000, annual_rate=20) == 933.33
    assert loans.monthly_interest(10000) == 150.0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_emi():
    loans = load(__file__, "loans")
    assert loans.emi(100000, 12, 12) == 8884.88
    assert loans.emi(12000, 0, 12) == 1000.0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_overdue_bucket():
    loans = load(__file__, "loans")
    days = [-2, 0, 1, 30, 31, 60, 61]
    expected = ["on time", "on time", "1 to 30", "1 to 30", "31 to 60", "31 to 60", "over 60"]
    assert [loans.overdue_bucket(d) for d in days] == expected


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_summary():
    loans = load(__file__, "loans")
    assert loans.summary([4910, 4910, 2000]) == (3, 11820, 3940.0)
    assert loans.summary([1, 1, 2]) == (3, 4, 1.33)
    assert loans.summary([]) == (0, 0, None)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_share_examples():
    examples = load(__file__, "loans").SHARE_EXAMPLES
    assert len(examples) >= 3, "Write at least three examples in SHARE_EXAMPLES."
    assert agrees(lambda p, w: None if w == 0 else round(100 * p / w, 1), examples), (
        "One of your expected answers is wrong. Work it out again by hand."
    )
    assert not agrees(lambda p, w: None if w == 0 else round(p / w, 1), examples), (
        "Your examples did not notice a share that forgets to multiply by 100."
    )
    assert not agrees(lambda p, w: None if w == 0 else 100 * p / w, examples), (
        "Your examples did not notice a share that forgets to round."
    )
    assert not agrees(lambda p, w: round(100 * p / w, 1), examples), (
        "Your examples did not notice a share that crashes when whole is 0."
    )


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_approval_report():
    loans = load(__file__, "loans")
    small = [
        {"channel": "app", "status": "approved"},
        {"channel": "app", "status": "rejected"},
        {"channel": "partner", "status": "dropped"},
    ]
    assert loans.approval_report(small) == {"app": 50.0, "partner": 0.0}
    with open(LUIT.parent / "applications.csv", newline="", encoding="utf-8-sig") as f:
        real = list(csv.DictReader(f))
    assert loans.approval_report(real) == {"branch": 67.8, "app": 56.5, "partner": 67.2}
