import pytest
import csv
from collections import Counter

from helpers import DATA, load

hello = load(__file__, "hello_data")


def branches():
    with open(DATA / "luit" / "branches.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_q1_hello_data():
    assert hello.hello_data() == "Hello, data!"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_count_branches():
    assert hello.count_branches() == len(branches())


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_first_branch():
    oldest = min(branches(), key=lambda row: row["opened_on"])
    assert hello.first_branch_city() == oldest["branch_name"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_state():
    states = Counter(row["state"] for row in branches())
    assert hello.state_with_most_branches() == states.most_common(1)[0][0]
