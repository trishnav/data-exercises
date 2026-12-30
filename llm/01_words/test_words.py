import pytest
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from helpers import ROOT, load

ex = load(__file__, "words")
SMALL = ["the app is slow", "the EMI is wrong", "the app app crashed"]


def complaints():
    return pd.read_csv(ROOT / "llm" / "01_words" / "complaints.csv")


def test_q1_words():
    got = ex.words("My EMI was cut TWICE!")
    assert got is not None, "words() returned nothing. Replace `pass` with your code and return the list."
    assert got == ["my", "emi", "was", "cut", "twice"]
    assert ex.words("Paid 500, twice?") == ["paid", "500", "twice"], "Keep numbers and drop commas and question marks."
    assert ex.words("") == []


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_build_vocabulary():
    got = ex.build_vocabulary(SMALL)
    assert got is not None, "build_vocabulary() returned nothing."
    assert got == ["app", "crashed", "emi", "is", "slow", "the", "wrong"], "Each word once, in small letters, sorted."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_count_vector():
    got = ex.count_vector("The app, the app!", ["app", "emi", "the"])
    assert got is not None, "count_vector() returned nothing."
    assert list(got) == [2, 0, 2]
    assert list(ex.count_vector("the snapp", ["app", "the"])) == [0, 1], "Count whole words, not pieces of words."
    assert list(ex.count_vector("hello", ["app"])) == [0], "A word outside the vocabulary is ignored."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_idf():
    got = ex.idf(SMALL, ["app", "emi", "the"])
    assert got is not None, "idf() returned nothing."
    assert np.allclose(got, [1.2877, 1.6931, 1.0], atol=0.001), f"Got {got}. Count texts that contain the word, not how often it is used."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_cosine():
    got = ex.cosine(np.array([1, 1, 0]), np.array([1, 0, 1]))
    assert got is not None, "cosine() returned nothing."
    assert abs(got - 0.5) < 1e-9
    assert abs(ex.cosine(np.array([1, 2]), np.array([10, 20])) - 1) < 1e-9, "Only the direction counts, not the length."
    assert ex.cosine(np.array([1, 0]), np.array([0, 3])) == 0
    assert ex.cosine(np.array([0, 0]), np.array([1, 2])) == 0, "A vector of zeros has no direction. Return 0.0 for it."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_most_similar():
    got = ex.most_similar("the app", SMALL)
    assert got is not None, "most_similar() returned nothing."
    assert got == "the app app crashed"
    texts = list(complaints()["text"])
    assert "OTP" in ex.most_similar("no OTP on my phone", texts)
    assert "NOC" in ex.most_similar("where is my NOC", texts)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_train_router():
    data = complaints()
    train_x, test_x, train_y, test_y = train_test_split(
        data["text"], data["team"], test_size=30, random_state=0, stratify=data["team"])
    model = ex.train_router(train_x, train_y)
    assert model is not None, "train_router() returned nothing. Return the fitted model."
    assert set(model.classes_) == {"app", "documents", "payments"}
    share = (model.predict(test_x) == test_y).mean()
    assert share > 0.6, f"Only {share:.0%} right on new complaints. A guess gets 33%."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_route():
    data = complaints()
    model = ex.train_router(data["text"], data["team"])
    got = ex.route(model, "the app shows an error when I log in", 0.4)
    assert got is not None, "route() returned nothing."
    assert got == "app"
    assert ex.route(model, "please send the NOC letter for my loan", 0.4) == "documents"
    assert ex.route(model, "zebra umbrella", 0.6) == "a person", "The model knows none of these words, so it can't be sure."
    assert ex.route(model, "the app shows an error when I log in", 1.0) == "a person"
