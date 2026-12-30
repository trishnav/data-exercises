# 15 Data leakage

A colleague at Luit Finance is proud: "I joined two more tables and the average precision went from 0.43 to almost 1!" Nobody can see the future that well. Find out what went wrong, repair it, and tell him what his model is really worth.

Fill in the functions in `leakage.py`. The top of the file is given. `build_table()` makes his table. It has the honest columns in `HONEST`, a `customer_id`, and these five new ones:

| Column | Meaning |
|---|---|
| `amount_paid` | rupees paid for this EMI |
| `outstanding` | what is still open on the loan today, in November 2026 |
| `days_late` | days between the due date and the payment |
| `loan_age_days` | days between the day the loan was paid out and the due date |
| `loan_bounce_rate` | share of all EMIs of this loan that bounced |

The model must run a few days **before** the due date.

1. `known_too_late()`: return a list with the names of the new columns that the model can't know at that moment. There are four.
2. `score_alone(table, column)`: a leak is often far too good on its own. Fill the gaps of the column with its median. Return the average precision of the column alone, used in place of a chance, rounded to 2 decimals. Low values may point to a bounce too, so also try the column with a minus in front, and return the better score.
3. `suspects(table, columns, limit)`: return the names of the columns that score at least `limit` alone, highest score first.
4. `shared_customers(train, valid)`: return the share of rows in `valid` whose customer is also in `train`, rounded to 2 decimals.
5. `honest_bounce_rate(table)`: repair `loan_bounce_rate`. Return a Series with the share of the *earlier* EMIs of the loan that bounced. Use `past_bounces` and `emi_no`. The first EMI has no earlier ones and gets 0.
6. `fill_missing(train, valid, column)`: fill the gaps in both tables with the median of the column in `train`. Return the two filled Series in a tuple. Do not change the tables.
7. `mixed_and_grouped(table, columns)`: put a `SimpleImputer(strategy="median")` and a `RandomForestClassifier(n_estimators=60, random_state=0)` in a Pipeline. Take the mean average precision from two cross-validations: `KFold(5, shuffle=True, random_state=0)`, and `GroupKFold(5)` with `customer_id` as groups. Return a dictionary with `mixed` and `grouped`, rounded to 2 decimals.
8. `before_and_after(table)`: train `make_model()` on due dates before 2026-05-01 and score it with average precision on 2026-05-01 to 2026-07-31. Do it once with `HONEST` and all five new columns, and once without the leaks from question 1. Return a dictionary with `with_leaks` and `without_leaks`, rounded to 2 decimals.

## Test it

```bash
pytest ml/15_leakage
```

Only the first test runs at the start. When it passes, open `test_leakage.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For each column, ask: on the day before the due date, is this number already in the books?
- `isin` tells you, for each row, if a value appears in another column.
- `series.where(condition, 0)` keeps the value where the condition is true and puts 0 everywhere else.
- `cross_val_score` takes the customers in `groups=`.
