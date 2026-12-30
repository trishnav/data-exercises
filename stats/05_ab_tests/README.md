# 05 A/B tests

Luit Finance sent a reminder message to 420 accounts and sent nothing to another 420. The file `data/luit/reminder_test.csv` has one row per account: `group_name` is `reminder` or `no_reminder`, and `paid_on_time` is 1 or 0. The manager wants to know if every customer should get the message.

Fill in the functions in `ab_tests.py`. In all of them, `test` is that table.

1. `group_sizes(test)`: return a dictionary with the number of accounts in each group.
2. `product_mix(test)`: return a table with one row per product and one column per group. Each cell is the percent of that group's accounts with that product, rounded to 1 decimal, so each column adds up to about 100.
3. `on_time_rates(test)`: return a dictionary with the keys `reminder`, `no_reminder` and `difference`. The first two are the percent paid on time. The difference is reminder minus no_reminder, in points. Work it out first, then round all three to 1 decimal.
4. `difference_interval(new, old)`: both are Series of 0 and 1. Return the low and the high end of the 95% interval for the mean of `new` minus the mean of `old`. Keep them as shares between -1 and 1, and don't round.
5. `sample_size(p_old, p_new)`: return how many accounts EACH group needs to notice a change from `p_old` to `p_new`. Use the formula from the lesson, with 7.84, and round up to a whole number.
6. `peek(test, step)`: pretend you check the test after every `step` rows, from the top of the file. Return the list of p-values you would see, each rounded to 3 decimals. Use only full steps: with 840 rows and a step of 500 you check once.
7. `decide(low, high, smallest_worth_it)`: return `"launch"` if the whole interval is at or above `smallest_worth_it`, `"stop"` if the whole interval is below it, and `"not sure yet"` otherwise.
8. `decide_by_product(test, smallest_worth_it)`: make the decision of question 7 for each product alone. Return a dictionary from product to decision, in alphabetical order. Then ask yourself: does any product give the manager a clear answer?

## Test it

```bash
pytest stats/05_ab_tests
```

Only the first test runs at the start. When it passes, open `test_ab_tests.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `pd.crosstab(rows, columns, normalize="columns")` gives shares, not percents.
- `math.ceil(4.1)` is 5, and `math.sqrt` is the square root.
- In question 6, `range(step, len(test) + 1, step)` gives the numbers of rows, and `test.head(rows)` gives the accounts you have seen by then.
- Question 8 can use your functions from questions 4 and 7.
