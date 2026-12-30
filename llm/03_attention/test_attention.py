import pytest
import numpy as np
from helpers import load

ex = load(__file__, "attention")
TEXT = "the app is slow and the app is new and the branch is closed".split()
WORDS = np.array([[0.0, 2.0], [1.0, 1.0], [0.0, 1.0]])  # river, bank, flooded: (money, water)


def test_q1_count_next():
    got = ex.count_next(["a", "b", "a", "b", "a", "c"])
    assert got is not None, "count_next() returned nothing. Replace `pass` with your code and return the dictionary."
    assert got == {"a": {"b": 2, "c": 1}, "b": {"a": 2}}, "The last word has no next word, so it gets no entry of its own."
    assert ex.count_next(TEXT)["the"] == {"app": 2, "branch": 1}
    assert ex.count_next(["one"]) == {}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_next_word_chances():
    got = ex.next_word_chances({"the": {"app": 3, "branch": 1}}, "the")
    assert got is not None, "next_word_chances() returned nothing."
    assert got == {"app": 0.75, "branch": 0.25}
    assert ex.next_word_chances({"the": {"app": 3}}, "zebra") == {}, "A word that was never seen has no followers."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_softmax():
    got = ex.softmax([2.0, 1.0, 0.0])
    assert got is not None, "softmax() returned nothing."
    assert np.allclose(got, [0.665, 0.245, 0.090], atol=0.001)
    assert np.allclose(ex.softmax([2.0, 1.0, 0.0], temperature=0.5), [0.867, 0.117, 0.016], atol=0.001), "Divide the scores by the temperature first."
    assert np.allclose(ex.softmax([[1.0, 1.0], [0.0, -np.inf]]), [[0.5, 0.5], [1.0, 0.0]]), "In a table, every row adds up to 1."
    assert np.allclose(ex.softmax([1000.0, 1000.0]), [0.5, 0.5]), "Subtract the highest score first, or large scores become too big."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_pick_word():
    words, scores = ["rice", "tea", "bricks"], [2.0, 1.0, 0.0]
    got = ex.pick_word(words, scores, 0, np.random.default_rng(0))
    assert got is not None, "pick_word() returned nothing."
    assert got == "rice"
    rng = np.random.default_rng(1)
    cold = [ex.pick_word(words, scores, 0.3, rng) for _ in range(1000)]
    warm = [ex.pick_word(words, scores, 1, rng) for _ in range(1000)]
    hot = [ex.pick_word(words, scores, 5, rng) for _ in range(1000)]
    assert 0.60 < warm.count("rice") / 1000 < 0.73, "At temperature 1, rice should come about 67 times in 100."
    assert cold.count("rice") > warm.count("rice") > hot.count("rice"), "A higher temperature picks unlikely words more often."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_attention_scores():
    got = ex.attention_scores(WORDS, WORDS)
    assert got is not None, "attention_scores() returned nothing."
    want = np.array([[4, 2, 2], [2, 2, 1], [2, 1, 1]]) / np.sqrt(2)
    assert np.allclose(got, want), "Multiply queries with keys turned on their side, and divide by the root of the vector size."
    assert ex.attention_scores(np.ones((2, 4)), np.ones((3, 4))).shape == (2, 3)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_hide_future():
    scores = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    got = ex.hide_future(scores)
    assert got is not None, "hide_future() returned nothing."
    no = -np.inf
    assert np.array_equal(got, [[1, no, no], [4, 5, no], [7, 8, 9]])
    assert scores[0, 1] == 2, "Work on a copy. Don't change the table you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_attention():
    got = ex.attention(WORDS, WORDS, WORDS)
    assert got is not None, "attention() returned nothing."
    new, weights = got
    assert np.allclose(weights.sum(axis=1), 1)
    assert np.allclose(weights[0], [1, 0, 0]), "The first word can only look at itself."
    assert np.allclose(weights[1], [0.5, 0.5, 0], atol=0.001)
    assert np.allclose(new[1], [0.5, 1.5], atol=0.001), "Next to `river`, the word `bank` should move towards water."
    changed = WORDS.copy()
    changed[2] = [9, 9]
    assert np.allclose(ex.attention(changed, changed, changed)[0][:2], new[:2]), "Changing a later word must not change the earlier ones."
