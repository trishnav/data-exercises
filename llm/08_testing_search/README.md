# 08 Testing the search

You have three ways to search and many small ideas to improve them. Without a measurement, you would choose by feeling. You write the tools that turn "it looks better" into a number.

The questions are in `data/handbook/questions.csv`: `question_id`, `question`, `kind`, `page`, `evidence` and `short_answer`. A chunk is right if it comes from the right `page` **and** holds the `evidence`, a few words that carry the answer. A chunk is a dictionary with at least `page` and `text`.

Fill in the functions in `evaluate.py`. `one_line` is given.

1. `recall_at(ranks, k)`: `ranks` is a list with the rank of the first right chunk for each question, or `None` if there was none. Return the share (0 to 1) of questions with a rank of `k` or better.
2. `mean_reciprocal_rank(ranks)`: return the mean of 1 / rank. `None` counts as 0.
3. `is_right(chunk, page, evidence)`: return `True` if the chunk is right. Use `one_line` on both texts.
4. `first_right(found, page, evidence)`: `found` is a list of chunks, best first. Return the rank of the first right one, counting from 1, or `None`.
5. `rank_questions(search, questions)`: `search` is a function. `search(question)` returns a list of chunks, best first. For each question that has a page, make a dictionary with `question_id`, `kind` and `rank`. Return the list.
6. `recall_by_kind(results, k)`: `results` is the list from question 5. Return a dictionary with the recall at `k` for each `kind`, rounded to 2 decimals.
7. `compare(before, after, k)`: both are lists from question 5, for the same questions. Return `{"fixed": [...], "broken": [...]}` with the question ids, sorted. Fixed means outside the first `k` before and inside now. Broken is the opposite.
8. `decide(before, after, k, smallest=2)`: a change can fix one question and break another. The gain is fixed minus broken. Return `"keep the change"` if the gain is at least `smallest`, `"go back"` if it is `-smallest` or worse, and `"no clear difference"` for anything between.

## Test it

```bash
pytest llm/08_testing_search
```

Only the first test runs at the start. When it passes, open `test_evaluate.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `None <= 3` is an error in Python. Check for `None` first.
- `enumerate(found, 1)` counts from 1.
- `questions[questions["page"].notna()]` keeps the questions that the handbook answers.
- Question 7: two sets make this short. `a - b` is everything in `a` that isn't in `b`.
