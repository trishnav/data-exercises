# 07 Metrics

It is the evening of 30 November 2026. The managers of Luit Finance want their numbers for tomorrow's meeting. After that, you work out two metrics for a real online marketplace.

## Part 1: the lender, in `metrics.sql`

Write one SQLite query under each `-- Q` line, on `data/luit/luit.db`. Use the column names given here. Round percents to 1 decimal.

1. The approval rate of all applications, in percent, as `approval_rate`. Count only decided applications: approved or rejected. Dropped ones were never decided.
2. The same for each product: `product`, `approval_rate`.
3. The on-time rate for each month from June 2026, by due date: `month` (like `2026-06`) and `on_time_rate`, the percent of EMIs due in that month that were paid on or before the due date. An unpaid EMI is not on time. Oldest month first.
4. Two numbers in one row, for EMIs that are due before 30 November 2026 and not paid at all: `overdue_amount`, the total rupees, and `overdue_loans`, the number of different loans.
5. The overdue loans of question 4 by days past due. The days past due of a loan are the days from its oldest unpaid due date to 30 November 2026. Return `bucket` and `loans`, with the buckets `1-30`, `31-90` and `over 90`, in that order.
6. Every branch against its target for October 2026: `branch_name`, `disbursed_lakh` (the total principal of loans given out in that month, in lakh), `target_lakh` and `percent_of_target`. All 8 branches must be there, with 0 for a branch that gave no loans. Best percent first.

## Part 2: the shop, in `shop.py`

The tables are in `data/olist`.

7. `average_order_value(orders, payments)`: the total `payment_value` of delivered orders divided by the number of delivered orders, rounded to 2 decimals. The money is in Brazilian reais. One order can have several payments.
8. `repeat_rate(orders, customers)`: the percent of people with two or more delivered orders, out of all people with at least one. Round to 1 decimal. In this data `customer_id` is new for every order. The person is `customer_unique_id`.

## Test it

```bash
pytest stats/07_metrics
```

Only the first test runs at the start. When it passes, open `test_metrics.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For each rate, write down in words what goes on top and what goes below before you write the query.
- `julianday(date)` turns a date into a number, so you can subtract two dates.
- In question 6, think about where the month condition goes. In `WHERE`, it removes the branch that had no loans.
- 1 lakh is 100,000. Divide by `100000.0`, not `100000`, or SQLite cuts off the decimals.
