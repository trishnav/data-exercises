import pytest
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "first_model")

TINY = pd.DataFrame({"loan_id": [1, 2, 3], "principal": [10000, 20000, 40000], "amount_due": [700, 1300, 2500]})


def luit():
    return pd.read_csv(DATA / "luit" / "loans.csv"), pd.read_csv(DATA / "luit" / "emis.csv")


def test_q1_features():
    got = ex.pick_features(TINY)
    assert got is not None, "pick_features() returned nothing. Replace `pass` with your code and return the answer."
    assert getattr(got, "shape", None) == (3, 1), "The features must be a table with 3 rows and 1 column. Use double square brackets."
    assert list(got.columns) == ["principal"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_label():
    got = ex.pick_label(TINY)
    assert got is not None, "pick_label() returned nothing."
    assert got.shape == (3,), "The label must be one column. Use single square brackets."
    assert list(got) == [700, 1300, 2500]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_train():
    model = ex.train(TINY)
    assert model is not None, "train() returned nothing. Return the model."
    assert hasattr(model, "coef_"), "The model has not learned yet. Call fit() before you return it."
    assert abs(model.coef_[0] - 0.06) < 1e-6 and abs(model.intercept_ - 100) < 1e-4


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_predict_emi():
    got = ex.predict_emi(ex.train(TINY), 30000)
    assert got is not None, "predict_emi() returned nothing."
    assert isinstance(got, int), f"Return one plain whole number, not {type(got).__name__}."
    assert got == 1900


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_predict_many():
    got = ex.predict_many(ex.train(TINY), [50000, 10000, 15000])
    assert got is not None, "predict_many() returned nothing."
    assert list(got) == [3100, 700, 1000], "Keep the order of the loans."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_bike_loans():
    loans = pd.DataFrame({"loan_id": [1, 2, 3], "product": ["bike", "bike", "phone"],
                          "principal": [80000, 90000, 20000], "tenure_months": [18, 12, 18]})
    emis = pd.DataFrame({"loan_id": [1, 1, 2, 3], "emi_no": [1, 2, 1, 1], "amount_due": [5000, 5000, 8000, 1300]})
    got = ex.bike_loans(loans, emis)
    assert got is not None, "bike_loans() returned nothing."
    assert list(got.columns) == ["principal", "amount_due"]
    assert got.values.tolist() == [[80000, 5000]], "Only bikes, only 18 months, and one row for each loan."
    assert len(ex.bike_loans(*luit())) == 238


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_biggest_loan():
    small = ex.train(TINY)
    assert ex.biggest_loan(small, 1300) == 20000, "An EMI equal to the budget still fits."
    assert ex.biggest_loan(small, 1330) == 20000, "Only whole thousands."
    assert ex.biggest_loan(small, 100) == 0, "Return 0 when no loan fits."
    assert ex.biggest_loan(small, 1000000) == 150000, "Luit lends 150000 at most."
    real = ex.train(ex.bike_loans(*luit()))
    assert 78000 <= ex.biggest_loan(real, 5000) <= 82000
