# 01 Model cards

Luit Finance has a model that guesses which EMIs will bounce, so that the office can call these customers before the due date. Before anyone uses it, you write its model card: one page that says what it is for, how good it is, and where it is weak.

The file `test_scores.csv` has 2,865 EMIs due from September to early November 2026. The model was trained only on EMIs due before August 2026.

| Column | Meaning |
|---|---|
| `emi_id`, `due_date`, `product`, `branch_id`, `emi_no` | As in the Luit tables |
| `emi_group` | How far the loan is: `1 to 3`, `4 to 9`, `10 or more` |
| `score_known` | `yes` if the customer has a bureau score |
| `bounced_last` | 1 if the EMI before this one bounced |
| `chance` | The probability of a bounce, from the model |
| `bounced` | What really happened: 1 is a bounce |

An EMI is flagged, which means the office calls, if `chance` is at least `cutoff`.

Fill in the functions in `model_card.py`.

1. `results(rows, cutoff=0.2)`: return a dictionary with these keys, in this order: `rows`, `bounced` (how many), `flagged_pct` (percent of rows that are flagged), `precision` and `recall`. The last three are percents with 1 decimal. If precision or recall would divide by zero, use `None`.
2. `results_by(rows, column, cutoff=0.2)`: return a DataFrame with one row for each group in `column`, sorted, and the five values of question 1 as columns. The group names are the index.
3. `mark_small(table, min_bounced=30)`: a recall from five bounces means nothing. Return a copy of a table from question 2 with a new column `enough`: `True` if the group has at least `min_bounced` bounces.
4. `weakest_group(table)`: `table` comes from question 3. Return the name of the group with the lowest recall. Look only at groups with `enough`.
5. `to_markdown(table, columns)`: return a Markdown table as text. The first column is called `group` and holds the index. Then come the chosen `columns`, in that order. The second line is `|---|` and so on, one `---` for each column.
6. `write_card(title, parts)`: `parts` is a dictionary from part name to text. Return `# title`, then `## name` and the text for each name in `PARTS`, in that order, with empty lines between them. If a part is missing or has only spaces, raise a `ValueError` that names it.
7. `find_limits(rows, columns, cutoff=0.2, points=10)`: the manager asks "Where should we not trust it?" For each column, find the weakest group with the default of question 3. If its recall is at least `points` below the recall of all rows, add this sentence to a list: `For product bike, the model finds 31.1% of the bounces. For all rows it is 54.7%.`

## Test it

```bash
pytest work/01_model_card
```

Only the first test runs at the start. When it passes, open `test_model_card.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- For two True/False Series, `(a & b).sum()` counts the rows where both are true.
- Question 2: `for name, group in rows.groupby(column)` gives you each group as its own small table. `pd.DataFrame(dictionary).T` turns columns into rows.
- Question 4: `idxmin()` gives the index of the lowest value. After question 2 the numbers may be stored as general objects, so use `.astype(float)` first.
- Question 7 needs no new idea. It uses questions 1 to 4.
