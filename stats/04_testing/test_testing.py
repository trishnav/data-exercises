import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "testing")


def luit():
    return pd.read_csv(DATA / "luit" / "emis.csv"), pd.read_csv(DATA / "luit" / "loans.csv")


def test_q1_difference():
    got = ex.difference([4, 6, 8], [1, 2, 3])
    assert got is not None, "difference() returned nothing. Replace `pass` with your code and return the answer."
    assert abs(got - 4) < 1e-9
    assert abs(ex.difference([1, 1], [2, 4]) + 2) < 1e-9, "Keep the sign: a smaller first group gives a negative number."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_shuffled_difference():
    rng = np.random.default_rng(0)
    a, b = [0, 0], [6]
    got = [ex.shuffled_difference(a, b, rng) for _ in range(200)]
    assert None not in got, "shuffled_difference() returned nothing."
    assert {round(float(x), 6) for x in got} == {-6.0, 3.0}, "Deal the mixed values into groups of the same sizes as before."
    assert a == [0, 0] and b == [6], "Do not change the lists you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_p_value_by_shuffling():
    p = ex.p_value_by_shuffling([1, 2, 3], [10, 11, 12])
    assert p is not None, "p_value_by_shuffling() returned nothing."
    assert 0.07 < p < 0.13, f"Expected about 0.10, got {p}. Did you count big differences in both directions?"
    assert ex.p_value_by_shuffling([5, 5, 5], [5, 5, 5]) == 1
    far = ex.p_value_by_shuffling(list(range(30)), list(range(100, 130)), shuffles=500)
    assert abs(far - 1 / 501) < 1e-9, "Count the real result as one of the deals, so the p-value is never 0."
    a, b = [3, 9, 4, 7], [8, 2, 6, 11]
    assert ex.p_value_by_shuffling(a, b, seed=7) == ex.p_value_by_shuffling(a, b, seed=7), "Use the seed."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_p_value_by_t_test():
    p = ex.p_value_by_t_test([1, 2, 3, 4], [10, 20, 30, 40, 50])
    assert p is not None, "p_value_by_t_test() returned nothing."
    assert abs(p - 0.0174) < 0.0005, f"Got {p:.4f}. Did you use equal_var=False?"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_first_emi_late():
    emis = pd.DataFrame({
        "loan_id": [1, 1, 2, 3, 4],
        "emi_no": [1, 2, 1, 1, 1],
        "due_date": ["2026-01-05", "2026-02-05", "2026-01-05", "2026-01-05", "2026-01-05"],
        "paid_on": ["2026-01-05", "2026-02-09", "2026-01-06", None, "2026-03-01"],
    })
    loans = pd.DataFrame({"loan_id": [1, 2, 3, 4], "product": ["phone", "phone", "phone", "bike"]})
    got = ex.first_emi_late(emis, loans, "phone")
    assert got is not None, "first_emi_late() returned nothing."
    assert sorted(got) == [0, 1, 1], "Paid on the due date is on time. Never paid is late. Look only at EMI number 1."
    real = ex.first_emi_late(*luit(), "phone")
    assert (len(real), real.sum()) == (261, 60)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_compare_products():
    emis, loans = luit()
    got = ex.compare_products(emis, loans, "phone", "bike")
    assert got is not None, "compare_products() returned nothing."
    assert list(got) == ["first", "second", "difference", "p_value"]
    assert got["first"] == 23.0 and got["second"] == 8.6 and got["difference"] == 14.4
    assert got["p_value"] < 0.001
    assert abs(ex.compare_products(emis, loans, "phone", "personal")["p_value"] - 0.026) < 0.0011


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_verdict():
    assert ex.verdict(4, 0.30, 2) == "not enough evidence"
    assert ex.verdict(4, 0.05, 2) == "not enough evidence", "Only a p-value below 0.05 counts."
    assert ex.verdict(1, 0.001, 2) == "real but too small to matter"
    assert ex.verdict(-4, 0.001, 2) == "real and big enough to matter", "A drop of 4 is as big as a rise of 4."
    assert ex.verdict(2, 0.001, 2) == "real and big enough to matter"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_age_verdict():
    calls = pd.read_csv(DATA / "bank" / "bank_calls.csv")
    got = ex.age_verdict(calls, 5)
    assert got is not None, "age_verdict() returned nothing."
    assert got[0] == 1.0
    assert got[1] == "real but too small to matter"
    assert ex.age_verdict(calls, 0.5)[1] == "real and big enough to matter"
