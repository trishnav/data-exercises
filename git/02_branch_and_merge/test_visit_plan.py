import pytest
import csv
from pathlib import Path

from helpers import DATA

PLAN = Path(__file__).resolve().parent / "visit_plan.txt"


def plan_lines():
    return [line.strip() for line in PLAN.read_text(encoding="utf-8").splitlines()]


def value(label):
    """Return the text after `label:` in the plan."""
    found = [line for line in plan_lines() if line.startswith(label + ":")]
    assert found, f"There is no line that starts with '{label}:' in visit_plan.txt"
    return found[-1].split(":", 1)[1].strip()


def test_q1_week_2():
    assert value("Week 2") == "Jorhat"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_week_3():
    assert value("Week 3") == "Silchar"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_week_4():
    assert value("Week 4") == "Tezpur and Shillong"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_conflict_is_cleaned_up():
    for line in plan_lines():
        assert not line.startswith(("<<<<<<<", "=======", ">>>>>>>")), f"A conflict marker is still there: {line}"
    weeks = [line.split(":")[0] for line in plan_lines() if line.startswith("Week")]
    assert weeks == ["Week 1", "Week 2", "Week 3", "Week 4"], f"Each week should appear once, in order. Found: {weeks}"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_not_in_the_plan():
    with open(DATA / "luit" / "branches.csv", newline="", encoding="utf-8") as f:
        every = {row["branch_name"] for row in csv.DictReader(f)}
    visits = " ".join(value(f"Week {n}") for n in range(1, 5))
    left = {name for name in every if name not in visits}
    answer = {name.strip() for name in value("Not in the plan").split(",") if name.strip()}
    assert answer, "The 'Not in the plan:' line is still empty"
    assert answer - every == set(), f"These are not Luit branches: {sorted(answer - every)}"
    assert len(answer) == len(left), f"Expected {len(left)} branches, you wrote {len(answer)}"
    assert answer == left, "One of the branches you wrote is already in the plan"
