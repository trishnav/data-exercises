# 08 Cohorts

"Fewer customers come back for a second loan than last year." Is it true, or have the new customers just had less time? You follow groups of loans by the month they started. This exercise uses pandas, because a cohort table is a pivot table.

Fill in the functions in `cohorts.py`. `loans` and `emis` are the tables of Luit Finance. Dates in them are text like `2026-03-14`. The last day in the data is 30 November 2026.

1. `add_cohort(loans)`: return a copy of the loans with a new text column `cohort`: the month of `disbursed_on`, like `2026-03`.
2. `cohort_sizes(loans)`: return a Series with the number of loans in each cohort, with the cohort as the index.
3. `add_age(emis, loans)`: return the EMIs with three new columns. `cohort` is the cohort of the loan. `months_since_start` is the number of calendar months from the month of `disbursed_on` to the month of `due_date`, so a loan from 20 November with an EMI due on 5 January gives 2. `late` is 1 if the EMI was paid after the due date or not at all, else 0.
4. `late_table(emis, loans)`: return a table with one row per cohort and one column per `months_since_start`. Each cell is the percent of EMIs that were late, rounded to 1 decimal. Months that have not happened yet stay empty.
5. `second_loans(loans)`: return one row per customer with the columns `customer_id`, `cohort` (the cohort of their first loan) and `days_to_second` (the days from the first loan to the second, empty if there is no second). If two loans start on the same day, the lower `loan_id` came first.
6. `returned_ever(people)`: `people` is the table from question 5. Return a Series from cohort to the percent of customers with a second loan so far, rounded to 1 decimal.
7. `returned_within(people, days, last_cohort)`: like question 6, but a customer counts as returned only if the second loan came within `days` days (that day included). Leave out cohorts after `last_cohort`. Everyone in the cohort stays in the denominator.
8. `compare_periods(people, days, early, recent)`: `early` and `recent` are tuples with a first and a last cohort, like `("2025-01", "2025-05")`. For each period, take all its customers together and find the percent who returned within `days` days. Return a dictionary with `early`, `recent` and `change` (recent minus early, in points), all rounded to 1 decimal. Then answer: is the sentence at the top true?

## Test it

```bash
pytest stats/08_cohorts
```

Only the first test runs at the start. When it passes, open `test_cohorts.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `loans["disbursed_on"].str[:7]` gives the month as text.
- With real dates, `.dt.year` and `.dt.month` give numbers. One year is 12 months.
- For question 5, sort first. Then `groupby("customer_id").cumcount()` numbers each customer's loans 0, 1, 2 and so on.
- A comparison with an empty value is False, which is just what question 7 needs.
