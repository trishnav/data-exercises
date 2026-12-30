import pytest
import pandas as pd

from helpers import DATA, load

selecting = load(__file__, "selecting")
LUIT = DATA / "luit"

PEOPLE = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, 5, 6],
    "full_name": ["Hiren Roy", "Rekha Deka", "Royan Das", "Nitu Bora", "Arup Roy", "Emon Rai"],
    "city": ["Jorhat", "Tezpur", "Jorhat", "Silchar", "Tezpur", "Silchar"],
    "occupation": ["salaried", "farmer", "salaried", "salaried", "student", "salaried"],
    "bureau_score": [750, 800, 749, None, 649, 650],
})


def customers():
    return pd.read_csv(LUIT / "customers.csv")


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def test_q1_only_approved():
    small = pd.DataFrame({"app_id": [1, 2, 3], "status": ["approved", "dropped", "approved"]})
    same(selecting.only_approved(small), pd.DataFrame({"app_id": [1, 3], "status": ["approved", "approved"]}))
    assert len(selecting.only_approved(pd.read_csv(LUIT / "applications.csv"))) == 1369


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_names_in_city():
    want = pd.DataFrame({"customer_id": [1, 3], "full_name": ["Hiren Roy", "Royan Das"]})
    same(selecting.names_in_city(PEOPLE, "Jorhat"), want)
    assert len(selecting.names_in_city(customers(), "Tezpur")) == 114


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_in_cities():
    same(selecting.in_cities(PEOPLE, ["Tezpur", "Silchar"]), PEOPLE.iloc[[1, 3, 4, 5]])
    same(selecting.in_cities(PEOPLE, ["Dibrugarh"]), PEOPLE.head(0))
    assert len(selecting.in_cities(customers(), ["Shillong", "Agartala"])) == 306


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_strong_salaried():
    same(selecting.strong_salaried(PEOPLE), PEOPLE.iloc[[0]])
    assert len(selecting.strong_salaried(customers())) == 188


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_name_contains():
    same(selecting.name_contains(PEOPLE, "roy"), PEOPLE.iloc[[0, 2, 4]])
    assert len(selecting.name_contains(customers(), "DEKA")) == 89


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_add_score_band():
    before = PEOPLE.copy()
    want = PEOPLE.copy()
    want["band"] = ["high", "high", "medium", "unknown", "low", "medium"]
    same(selecting.add_score_band(PEOPLE), want)
    same(PEOPLE, before)
    counts = selecting.add_score_band(customers())["band"].value_counts().to_dict()
    assert counts == {"medium": 1135, "high": 364, "low": 233, "unknown": 71}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_visit_list():
    small = pd.DataFrame({
        "loan_id": [5, 1, 2, 3, 4], "customer_id": [50, 10, 20, 30, 40],
        "product": ["bike", "bike", "personal", "phone", "bike"],
        "outstanding": [40000, 40000, 90000, 0, 60000],
    })
    want = pd.DataFrame({"loan_id": [4, 1, 5], "customer_id": [40, 10, 50], "outstanding": [60000, 40000, 40000]})
    same(selecting.visit_list(small, ["bike", "phone"], 10), want)
    real = selecting.visit_list(pd.read_csv(LUIT / "loans.csv"), ["bike", "phone"], 4)
    assert list(real["loan_id"]) == [1205, 1188, 1191, 1168]
