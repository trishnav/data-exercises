import pytest
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "leakage")


def luit():
    folder = DATA / "luit"
    return ex.build_table(*[pd.read_csv(folder / f"{name}.csv") for name in ["emi_features", "emis", "loans"]])


def test_q1_known_too_late():
    got = ex.known_too_late()
    assert got is not None, "known_too_late() returned nothing. Replace `pass` with your code and return a list."
    assert "loan_age_days" not in got, "The day the loan was paid out and the due date are both known early."
    assert len(got) == 4, f"There are 4 leaks among the 5 new columns. You named {len(got)}."
    assert "days_late" in got and "loan_bounce_rate" in got


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_score_alone():
    small = pd.DataFrame({"bounced": [1, 0, 0, 1], "a": [9, 1, 2, 8], "b": [1, 8, 9, 2], "c": [5, 1, None, 9]})
    got = ex.score_alone(small, "a")
    assert got is not None, "score_alone() returned nothing."
    assert got == 1.0
    assert ex.score_alone(small, "b") == 1.0, "A column can also point the other way: low values for bounces."
    assert ex.score_alone(small, "c") == 0.83, "Fill the gaps with the median of the column."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_suspects():
    table = luit()
    new = ["amount_paid", "outstanding", "days_late", "loan_age_days", "loan_bounce_rate"]
    got = ex.suspects(table, new + ["past_bounces"], 0.40)
    assert got is not None, "suspects() returned nothing."
    assert got == ["days_late", "loan_bounce_rate"], "Two leaks shout. The others hide, so a score alone is not enough."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_shared_customers():
    train, valid = pd.DataFrame({"customer_id": [1, 1, 2]}), pd.DataFrame({"customer_id": [2, 2, 3]})
    got = ex.shared_customers(train, valid)
    assert got is not None, "shared_customers() returned nothing."
    assert got == 0.67, "Two of the three rows in valid belong to customer 2, who is also in train."
    table = luit()
    may_to_july = (table["due_date"] >= "2026-05-01") & (table["due_date"] < "2026-08-01")
    assert ex.shared_customers(table[table["due_date"] < "2026-05-01"], table[may_to_july]) == 0.85


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_honest_bounce_rate():
    small = pd.DataFrame({"emi_no": [1, 2, 3, 5], "past_bounces": [0, 1, 1, 1]})
    got = ex.honest_bounce_rate(small)
    assert got is not None, "honest_bounce_rate() returned nothing."
    assert list(got) == [0, 1, 0.5, 0.25], "EMI number 5 has 4 earlier EMIs. The first EMI has none, so it gets 0."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_fill_missing():
    train = pd.DataFrame({"score": [600.0, 700.0, None, 800.0]})
    valid = pd.DataFrame({"score": [None, 100.0, 100.0]})
    got = ex.fill_missing(train, valid, "score")
    assert got is not None, "fill_missing() returned nothing."
    assert list(got[0]) == [600, 700, 700, 800]
    assert list(got[1]) == [700, 100, 100], "Use the median of train for both. The new rows must not help to choose it."
    assert train["score"].isna().sum() == 1, "Do not change the tables you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_mixed_and_grouped():
    table = luit()
    got = ex.mixed_and_grouped(table[table["due_date"] < "2026-05-01"], ex.HONEST)
    assert got is not None, "mixed_and_grouped() returned nothing."
    assert list(got) == ["mixed", "grouped"]
    assert got["mixed"] > got["grouped"] + 0.04, f"Mixed folds should look better than they are. Got {got}."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_before_and_after():
    got = ex.before_and_after(luit())
    assert got is not None, "before_and_after() returned nothing."
    assert list(got) == ["with_leaks", "without_leaks"]
    assert got["with_leaks"] > 0.9, "With the leaks inside, the model looks almost perfect."
    assert 0.35 < got["without_leaks"] < 0.52, "Remove all four leaks, and keep loan_age_days."
