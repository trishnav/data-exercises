# 03 How language models work

You build the small pieces inside a language model: counting next words, turning scores into chances, picking a word, and attention.

Fill in the functions in `attention.py`.

1. `count_next(words)`: `words` is a list. Return a dictionary of dictionaries. The outer key is a word, the inner dictionary says how often each other word came right after it. For `["a", "b", "a"]` it is `{"a": {"b": 1}, "b": {"a": 1}}`.
2. `next_word_chances(table, word)`: `table` comes from question 1. Return a dictionary with the probability of each next word. Return `{}` if the word isn't in the table.
3. `softmax(scores, temperature=1.0)`: divide the scores by the temperature. Then subtract the highest score, take `np.exp` of each, and divide by their sum. `scores` can be a list or a table. In a table, do this for every row on its own.
4. `pick_word(words, scores, temperature, rng)`: return one of the `words`. At temperature 0, return the word with the highest score. Otherwise pick by chance with `rng.choice` and the probabilities from question 3.
5. `attention_scores(queries, keys)`: both are tables with one row per word. Return `queries @ keys.T`, divided by the square root of the number of columns of `keys`.
6. `hide_future(scores)`: row 0 belongs to the first word, row 1 to the second. Return a copy of the square table in which every score to the right of the diagonal is `-np.inf`, so no word can look at a later word.
7. `attention(queries, keys, values)`: put it together. Work out the scores, hide the future, apply softmax, and mix the values with these weights. Return a tuple: the new vectors, and the weights.

## Test it

```bash
pytest llm/03_attention
```

Only the first test runs at the start. When it passes, open `test_attention.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `zip(words, words[1:])` gives every word together with the word after it.
- For tables, `scores.max(axis=-1, keepdims=True)` gives the highest score of each row, in a shape that you can subtract. It works for a plain list of scores too, after `np.asarray(scores, dtype=float)`.
- `np.triu(np.ones((3, 3)), k=1)` is a table with 1 above the diagonal and 0 elsewhere. An array of integers can't hold `-np.inf`, so make a copy with decimals first.
- `np.exp(-np.inf)` is 0. That is why a hidden word gets a weight of 0.
