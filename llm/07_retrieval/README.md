# 07 Finding the right page

Staff ask questions, and the handbook has 85 chunks. You build a search by words, a search by meaning, and one that joins them.

You don't need to download a model. The folder `data/handbook` holds everything:

| File | What it holds |
|---|---|
| `chunks.csv` | `id`, `page`, `heading` and `text` of 85 chunks, made as in the last exercise |
| `chunk_vectors.npy` | One row of 384 numbers for each chunk, from all-MiniLM-L6-v2 |
| `questions.csv` | 42 questions, with the right `page` for 34 of them |
| `question_vectors.npy` | One row for each question |

All vectors have length 1, so multiplying them gives the cosine similarity. A position counts from 0, a rank counts from 1.

Fill in the functions in `retrieval.py`.

1. `best_first(scores, k)`: return a list with the positions of the `k` highest scores, best first. With equal scores, the earlier position comes first.
2. `keyword_scores(question, texts)`: fit a `TfidfVectorizer(stop_words="english")` on `texts`. Return one array with the cosine similarity of the question and each text. `stop_words` leaves out very common words such as "the" and "how".
3. `ranks(scores)`: return an array with the rank of each score. The highest gets 1. `[0.2, 0.9, 0.5]` gives `[3, 1, 2]`.
4. `fuse(first, second, k=60)`: both are arrays of ranks for the same texts. Return the array `1 / (k + first) + 1 / (k + second)`.
5. `combined_search(question, question_vector, texts, vectors, k=3)`: rank all texts by words and by meaning, fuse the ranks, and return the positions of the best `k`.
6. `one_per_page(found, pages, k)`: `found` is a list of positions, best first, and `pages[i]` is the page of position `i`. Return the first `k` positions, but only the best one from each page.
7. `count_found(questions, question_vectors, chunks, chunk_vectors, k=3)`: the manager asks which search to use. For each question that has a page, check if one of the first `k` chunks comes from that page. Return a dictionary with the number of questions found by `words`, `meaning` and `both`, in this order.

## Test it

```bash
pytest llm/07_retrieval
```

Only the first test runs at the start. When it passes, open `test_retrieval.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `np.argsort(-scores, kind="stable")` gives the positions from the highest score to the lowest. `stable` keeps the order of equal scores.
- The rows of `TfidfVectorizer` are a sparse table. `.toarray()` turns the result into a normal one, and `.ravel()` makes it flat.
- Question 3: if you know the order from question 1, the first position in it gets rank 1, the second gets rank 2, and so on.
- An empty page is `NaN` in pandas, which isn't text. `isinstance(page, str)` tells you which ones to use.
