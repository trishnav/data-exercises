# 12 Dates and time series

When do people pay, when do they spend, and is business growing? Turn text into real dates and find out.

Open `dates.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `parse_dates(texts)`: a Series of text such as `05-12-2025`, with the day first. Return a Series of real dates.
2. `parse_mixed(texts)`: the bank statement mixes three styles: `05-12-2025`, `06/12/25` and `07 Dec 2025`. The day always comes before the month. Return a Series of real dates. Text that is no date becomes missing.
3. `weekday_counts(dates)`: `dates` is a Series of real dates. Return a Series with the number of dates on each weekday. Its index is `Monday` to `Sunday` in that order, with 0 for a day that never appears.
4. `add_days_late(emis)`: return a copy with a new last column `days_late`: the days from `due_date` to `paid_on`. Paid on time or early is 0. An EMI that isn't paid yet stays missing. Leave the two date columns as text.
5. `decision_days(applications)`: how fast does Luit Finance decide? Use only applications with a `decided_on`. Return one row for each month of `applied_on`. Columns: `month` (text such as `2026-05`), `decided` (how many), `average_days` from `applied_on` to `decided_on`, rounded to 1 decimal. Sorted by `month`.
6. `monthly_lending(loans)`: return one row for every month from the first `disbursed_on` to the last, also when nothing was lent in a month. Columns: `month` (text such as `2026-05`), `principal` (total lent), `change` (this month's total minus the month before, missing for the first month). Sorted by `month`.
7. `late_orders(orders)`: the Olist shop promised a date for each order. Use only orders that have an `order_delivered_customer_date`. An order is late when it arrived on a day after `order_estimated_delivery_date`. Arriving on the promised day, at any hour, is not late. Return one row for each month of `order_purchase_timestamp`. Columns: `month` (text such as `2018-03`), `delivered` (how many), `late_pct` (percent late, rounded to 1 decimal). Leave out months with no delivered order. Sorted by `month`.

## Test it

```bash
pytest python/12_dates
```

Only the first test runs at the start. When it passes, open `test_dates.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Two dates subtracted give a length of time. `.dt.days` makes it a number.
- `clip` can lift every negative number to 0, and it leaves missing values alone.
- `resample` finds the empty months for you. After it, `.dt.strftime` writes the month as text.
- In question 7, one column has a time and the other is always at midnight. Remove the time before you compare.
