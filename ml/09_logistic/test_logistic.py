import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "logistic")


def emis():
    return pd.read_csv(DATA / "luit" / "emi_features.csv")


def test_q1_sigmoid():
    got = ex.sigmoid(0)
    assert got is not None, "sigmoid() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 0.5, "A score of 0 means 50-50."
    assert abs(ex.sigmoid(2) - 0.8808) < 0.001
    assert np.allclose(ex.sigmoid(np.array([-2, 0, 2])), [0.1192, 0.5, 0.8808], atol=0.001), "It must work on arrays too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_chance_of_bounce():
    got = ex.chance_of_bounce([1, 2], [0.5, 0.25], -1)
    assert got is not None, "chance_of_bounce() returned nothing."
    assert abs(got - 0.5) < 1e-9, "0.5 + 0.5 - 1 is 0, and the sigmoid of 0 is 0.5."
    assert abs(ex.chance_of_bounce([3, 1], [1, -1], 0) - 0.8808) < 0.001


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_split_by_date():
    small = pd.DataFrame({"due_date": ["2026-04-30", "2026-05-01", "2026-07-31", "2026-08-01"], "bounced": [0, 1, 0, 1]})
    got = ex.split_by_date(small)
    assert got is not None, "split_by_date() returned nothing."
    assert [len(part) for part in got] == [1, 2, 1], "1 May belongs to valid and 1 August belongs to test."
    assert [len(part) for part in ex.split_by_date(emis())] == [5607, 2441, 3751]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_log_loss():
    got = ex.log_loss([1], [0.5])
    assert got is not None, "log_loss() returned nothing."
    assert abs(got - 0.6931) < 0.001
    assert abs(ex.log_loss([0], [0.9]) - 2.3026) < 0.001, "For a row with y = 0, the truth got the chance 1 - 0.9."
    assert abs(ex.log_loss([1, 0], [0.8, 0.4]) - (0.2231 + 0.5108) / 2) < 0.001, "Return the mean over the rows."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_times_the_odds():
    got = ex.times_the_odds(0)
    assert got is not None, "times_the_odds() returned nothing."
    assert got == 1, "A weight of 0 changes nothing, so the odds are multiplied by 1."
    assert ex.times_the_odds(0.45) == 1.57 and ex.times_the_odds(-0.28) == 0.76


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_train_model():
    train, valid, _ = ex.split_by_date(emis())
    model = ex.train_model(train)
    assert model is not None, "train_model() returned nothing. Return the fitted Pipeline."
    chance = model.predict_proba(valid[ex.FEATURES])[:, 1]
    assert 0.10 < chance.mean() < 0.16, "The mean chance should be close to the real share, about 13%."
    base = np.full(len(valid), train["bounced"].mean())
    assert ex.log_loss(valid["bounced"], chance) < ex.log_loss(valid["bounced"], base) - 0.03, "It should beat the baseline."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_call_list():
    train, valid, _ = ex.split_by_date(emis())
    model = ex.train_model(train)
    got = ex.call_list(model, valid, 100)
    assert got is not None, "call_list() returned nothing."
    assert list(got.columns) == ["emi_id", "chance"] and len(got) == 100
    assert got["chance"].is_monotonic_decreasing, "Put the highest chance first."
    assert "chance" not in valid.columns, "Do not change the table you were given."
    hits = valid.set_index("emi_id").loc[got["emi_id"], "bounced"].sum()
    assert hits >= 58, f"Only {hits} of your 100 EMIs bounced. Are these the highest chances of a bounce?"
