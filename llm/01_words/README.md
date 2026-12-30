# 01 Turning words into numbers

Luit Finance gets short complaints and has three teams: `payments`, `app` and `documents`. Today a person reads each complaint and passes it on. You build a small model that does the first sorting.

The file `complaints.csv` has 105 invented complaints with the columns `id`, `text` and `team`, 35 for each team. The tests load it for you.

Fill in the functions in `words.py`.

1. `words(text)`: return a list of the words in `text`, in small letters. A word is a run of the letters a to z and digits. Everything else is a gap.
2. `build_vocabulary(texts)`: return a list with every different word in all the texts, sorted from A to Z.
3. `count_vector(text, vocabulary)`: return a NumPy array with one number for each vocabulary word: how often it is in `text`. Ignore words that aren't in the vocabulary.
4. `idf(texts, vocabulary)`: return a NumPy array with one weight for each vocabulary word: `ln((1 + number of texts) / (1 + texts with the word)) + 1`.
5. `cosine(a, b)`: return the cosine similarity of two vectors as a number. If one of them has only zeros, return `0.0`.
6. `most_similar(text, texts)`: return the one text in the list `texts` that is most similar to `text`. Use the vocabulary and the idf of `texts`, multiply counts by idf, and compare with cosine.
7. `train_router(texts, teams)`: return a fitted scikit-learn pipeline with `TfidfVectorizer` and `LogisticRegression(max_iter=1000)`.
8. `route(model, text, cutoff)`: a wrong team costs the customer two days, so doubtful complaints go to a person. Return the team with the highest probability as text. If that probability is below `cutoff`, return `"a person"`.

## Test it

```bash
pytest llm/01_words
```

Only the first test runs at the start. When it passes, open `test_words.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `re.findall(r"[a-z0-9]+", ...)` from the lesson does the cutting. Think about capital letters first.
- A list has a method that counts one value: `["a", "b", "a"].count("a")` is 2.
- Question 4: `(counts > 0).sum(axis=0)` counts, for each column, the rows that have more than zero.
- Question 8: `model.predict_proba([text])` returns one row for each text, in the order of `model.classes_`. It wants a list, also for one text.
