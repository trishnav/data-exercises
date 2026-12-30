import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "features")

NUMBERS = ["monthly_income", "bureau_score"]
WORDS = ["product", "occupation", "channel"]


def luit():
    return pd.read_csv(DATA / "luit" / "applications.csv"), pd.read_csv(DATA / "luit" / "customers.csv")


def test_q1_missing_columns():
    got = ex.missing_columns(pd.DataFrame({"a": [1, None], "b": [1, 2], "c": ["x", None]}))
    assert got is not None, "missing_columns() returned nothing. Replace `pass` with your code and return the answer."
    assert list(got) == ["a", "c"]
    assert list(ex.missing_columns(luit()[1])) == ["bureau_score"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_fill_from_train():
    train = pd.DataFrame({"score": [600.0, 700, 900, None]})
    test = pd.DataFrame({"score": [None, 100.0]})
    got = ex.fill_from_train(train, test, "score")
    assert got is not None, "fill_from_train() returned nothing."
    assert list(got[0]["score"]) == [600, 700, 900, 700]
    assert list(got[1]["score"]) == [700, 100], "Fill the gaps in test with the median of train, not of test."
    assert train["score"].isna().sum() == 1, "Do not change the tables you were given. Work on copies."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_scale_from_train():
    train, test = pd.DataFrame({"income": [10.0, 30.0]}), pd.DataFrame({"income": [20.0, 50.0]})
    got = ex.scale_from_train(train, test, "income")
    assert got is not None, "scale_from_train() returned nothing."
    assert list(got[0]["income"]) == [-1, 1], "Did you use std(ddof=0)?"
    assert list(got[1]["income"]) == [0, 3], "Scale test with the mean and the spread of train."
    assert list(train["income"]) == [10, 30], "Do not change the tables you were given. Work on copies."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_category_columns():
    table = pd.DataFrame({"id": [1, 2, 3], "product": ["bike", "phone", "boat"]})
    got = ex.category_columns(table, "product", ["bike", "phone", "personal"])
    assert got is not None, "category_columns() returned nothing."
    assert list(got.columns) == ["id", "product_bike", "product_phone", "product_personal"]
    assert got.values.tolist() == [[1, 1, 0, 0], [2, 0, 1, 0], [3, 0, 0, 0]], "A category we don't know gets only zeros."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_build_prepare():
    prepare = ex.build_prepare(["score"], ["product"])
    assert prepare is not None, "build_prepare() returned nothing."
    prepare.fit(pd.DataFrame({"score": [1.0, 3, None], "product": ["bike", "phone", "bike"]}))
    got = prepare.transform(pd.DataFrame({"score": [2.0, None], "product": ["phone", "boat"]}))
    got = got.toarray() if hasattr(got, "toarray") else np.asarray(got)
    assert got.tolist() == [[0, 0, 1], [0, 0, 0]], "Numbers first, then words. An unknown word must not stop the code."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_build_model():
    model = ex.build_model(["size"], ["product"])
    assert model is not None, "build_model() returned nothing."
    table = pd.DataFrame({"size": [1.0, 2, 3, 4], "product": ["a", "b", "a", "b"]})
    model.fit(table, [10, 120, 30, 140])
    assert np.allclose(model.predict(pd.DataFrame({"size": [5.0], "product": ["b"]})), [150])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_amount_report():
    got = ex.amount_report(*luit())
    assert got is not None, "amount_report() returned nothing."
    assert list(got) == ["baseline", "model"]
    assert 27000 < got["baseline"] < 32000 and 16000 < got["model"] < 20000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_expected_cash():
    applications, customers = luit()
    table = applications.merge(customers, on="customer_id")
    model = ex.build_model(NUMBERS, WORDS).fit(table[NUMBERS + WORDS], table["amount_asked"])
    new = pd.DataFrame({
        "customer_id": [9001, 9002], "monthly_income": [25000, 40000], "bureau_score": [None, 760.0],
        "product": ["phone", "bike"], "occupation": ["salaried", "teacher"], "channel": ["app", "branch"],
    })
    got = ex.expected_cash(model, new)
    assert got is not None, "expected_cash() returned nothing."
    assert isinstance(got, int)
    assert 90000 < got < 120000
    assert abs(got - ex.expected_cash(model, new.head(1)) - ex.expected_cash(model, new.tail(1))) <= 1
