# 02 Watching a live model

Luit's bounce model was trained on EMIs due in 2025. In December 2025 the company began to give phone loans. The model still runs every month. You build the check that says if it can still be trusted.

| File | What it holds |
|---|---|
| `data/luit/emi_features.csv` | One row per EMI: `due_date`, `product`, `emi_no`, `past_bounces`, `bureau_score`, `emi_to_income`, `amount_due`, `bounced` and more |
| `live_scores.csv` in this folder | The EMIs due from January 2026, with `chance`, the probability that the old model gave |

Fill in the functions in `drift.py`.

1. `monthly_share(rows, column, value)`: return a Series. The index is the month as text, such as `2026-01`. The value is the percent of that month's rows in which `column` equals `value`, with 1 decimal.
2. `psi(old, new)`: two lists of shares, in the same order, each adding up to 1. Raise every share below 0.001 to 0.001. Return the sum of `(new - old) * ln(new / old)`.
3. `psi_categories(old, new)`: two Series of categories. Work out the share of each category and return the PSI. Include categories that appear in only one of the two.
4. `psi_numbers(old, new)`: two Series of numbers. Leave out missing values. Cut both into five groups at the 20%, 40%, 60% and 80% quantiles of `old`, and return the PSI. If some of these four quantiles are equal, use each one once.
5. `drift_report(old, new, columns)`: return a DataFrame with the columns `column`, `psi` (3 decimals) and `verdict`, largest PSI first, index from 0. Use question 4 for number columns and question 3 for the others. A PSI below 0.1 is `stable`, below 0.25 is `look closer`, and anything else is `changed`. Judge before you round.
6. `with_final_labels(rows, today, wait_days=30)`: the office says that a payment can still change for 30 days. Return only the rows that were due at least `wait_days` before `today`.
7. `expected_and_real(rows, group)`: return a DataFrame with one row per group and the columns `rows`, `expected` (mean of `chance`), `real` (mean of `bounced`) and `gap` (real minus expected). The last three are in percent with 1 decimal. Work out the gap before you round.
8. `advice(report, table, max_gap, min_rows)`: `report` comes from question 5, `table` from question 7. Look only at groups with at least `min_rows` rows. If a gap is larger than `max_gap`, in either direction, return `"retrain"`. Otherwise, if any verdict is `changed`, return `"watch closely"`. Otherwise return `"keep going"`.

## Test it

```bash
pytest work/02_drift
```

Only the first test runs at the start. When it passes, open `test_drift.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `rows["due_date"].str[:7]` is the month. You can group a Series by another Series: `values.groupby(month).mean()`.
- `np.maximum(shares, 0.001)` raises small values. Turn a list into an array first.
- `np.digitize(values, edges)` says for each value in which group it falls: 0, 1, 2 and so on. `np.unique` removes equal edges. Use the same edges for old and new.
- `pd.api.types.is_numeric_dtype(old[column])` is true for a column of numbers.
