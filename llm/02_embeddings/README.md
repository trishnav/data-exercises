# 02 Embeddings

Luit Finance has 40 short help pages, and customers never use the same words as the pages. You build a search that compares meaning.

The vectors are already made, so you don't need to download a model. They come from all-MiniLM-L6-v2 and have 384 numbers each.

| File | What it holds |
|---|---|
| `help_pages.csv` | `id`, `topic` and `text` of 40 help pages |
| `help_vectors.npy` | One row of 384 numbers for each page, in the same order |
| `questions.csv` | 10 customer questions, and `right_id`, the page that answers each one |
| `question_vectors.npy` | One row of 384 numbers for each question |

The tests load these files. A position counts from 0, so page 1 is at position 0.

Fill in the functions in `embeddings.py`.

1. `length(vector)`: return the length of a vector, the square root of the sum of its squares.
2. `similarities(query, vectors)`: `query` is one vector, `vectors` is a table with one vector per row. Return one array with the cosine similarity of `query` and each row. Don't assume that the lengths are 1.
3. `top_k(query, vectors, k)`: return a list with the positions of the `k` most similar rows, best first.
4. `search(query, vectors, texts, k, cutoff=0.0)`: return a list of tuples `(text, similarity)` for the best `k` texts, best first, similarity rounded to 2 decimals. Leave out every text with a similarity below `cutoff`, before you round.
5. `near_copies(vectors, cutoff)`: two pages may say the same. Return a list of tuples `(i, j)` for every pair of positions with a similarity of at least `cutoff`. `i` is always smaller than `j`. Sort by `i`, then `j`.
6. `guess_topic(query, vectors, topics)`: `topics` has one name for each row of `vectors`. Work out the average vector of each topic and return the name of the topic whose average is most similar to `query`.
7. `share_found(questions, right, vectors, k)`: the manager asks "How often does the search show the right page?" `questions` has one vector per row and `right` holds the right position for each question. Return the share (0 to 1) of questions whose right position is among the best `k`.

## Test it

```bash
pytest llm/02_embeddings
```

Only the first test runs at the start. When it passes, open `test_embeddings.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `vectors @ query` multiplies every row with the query and adds up, all in one go. `(vectors**2).sum(axis=1)` gives one sum per row.
- `np.argsort(scores)` gives positions from the lowest score to the highest. `[::-1]` turns an array around.
- Question 6: turn `topics` into an array first. Then `vectors[topics == "app"]` picks the rows of one topic. Look again at what `top_k` can do for you.
- After question 7, look at the questions that fail. Which page came first instead, and why?
