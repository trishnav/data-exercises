import pytest
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "trees")

LOANS = pd.DataFrame({
    "past_bounces": [0, 0, 1, 1, 2, 3, 4, 5],
    "bureau_score": [760, 640, 700, 655, 720, 650, 690, 610],
    "bounced":      [0, 0, 0, 0, 1, 1, 1, 1],
})


def luit():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    train = emis[emis["due_date"] < "2026-05-01"]
    valid = emis[(emis["due_date"] >= "2026-05-01") & (emis["due_date"] < "2026-08-01")]
    return train, valid


def test_q1_gini():
    got = ex.gini([1, 0])
    assert got is not None, "gini() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 0.5
    assert ex.gini([1, 1, 1]) == 0 and ex.gini([]) == 0, "A pure group and an empty group both have 0."
    assert abs(ex.gini([1, 0, 0, 0]) - 0.375) < 1e-9


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_split_gini():
    got = ex.split_gini([1, 2, 3, 4], [0, 0, 0, 1], 2)
    assert got is not None, "split_gini() returned nothing."
    assert abs(got - 0.25) < 1e-9, "The value 2 goes to the left group. Left is pure, right is half and half."
    assert abs(ex.split_gini([1, 2, 3, 4], [0, 1, 0, 1], 1) - (3 * 4 / 9) / 4) < 1e-9, "Weight each group by its number of rows."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_best_split():
    got = ex.best_split([1, 2, 5, 9], [0, 0, 1, 1])
    assert got is not None, "best_split() returned nothing."
    assert tuple(got) == (3.5, 0), "The best cut is halfway between 2 and 5, and both groups are then pure."
    cut, score = ex.best_split([4, 1, 1, 2], [1, 0, 1, 0])
    assert cut == 3 and abs(score - 1 / 3) < 1e-9, "The values may come unsorted and may repeat."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_first_question():
    got = ex.first_question(LOANS, ["bureau_score", "past_bounces"], "bounced")
    assert got is not None, "first_question() returned nothing."
    assert tuple(got) == ("past_bounces", 1.5)
    train, _ = luit()
    assert ex.first_question(train, ["emi_no", "past_bounces", "bounced_last"], "bounced") == ("past_bounces", 2.5)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_follow_the_tree():
    got = ex.follow_the_tree(0, 0, 700)
    assert got is not None, "follow_the_tree() returned nothing."
    assert got == 0.10
    assert ex.follow_the_tree(2, 1, 600) == 0.20, "The left branch never asks about the bureau score."
    assert ex.follow_the_tree(3, 0, 650) == 0.60 and ex.follow_the_tree(3, 0, 651) == 0.35


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_depth_scores():
    train, valid = luit()
    got = ex.depth_scores(train, valid, [2, 5, None])
    assert got is not None, "depth_scores() returned nothing."
    assert list(got.columns) == ["depth", "train", "valid"] and len(got) == 3
    assert got["train"].is_monotonic_increasing, "A deeper tree always fits the training rows better."
    assert got["train"].iloc[2] > 0.99, "Without a limit the tree learns every training row by heart."
    assert got["valid"].iloc[2] < 0.2 < got["valid"].iloc[1]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_check_the_rule():
    small = pd.DataFrame({"past_bounces": [3, 4, 5, 0], "bounced_last": [1, 1, 0, 0], "bounced": [1, 0, 1, 1]})
    got = ex.check_the_rule(small)
    assert got is not None, "check_the_rule() returned nothing."
    assert got == {"calls": 2, "precision": 0.5, "recall": 0.33}
    _, valid = luit()
    assert ex.check_the_rule(valid) == {"calls": 103, "precision": 0.58, "recall": 0.19}
