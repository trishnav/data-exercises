# 01 Averages

"What does our average customer earn?" The manager at Luit Finance wants one number. Your job is to give the right one, and to say how far people are from it.

Fill in the functions in `averages.py`. `values` is always a pandas Series of numbers. Don't round unless a task says so.

1. `mean_and_median(values)`: return the mean and the median, in that order.
2. `effect_of_one_value(values, new)`: add the number `new` to the values. Return two numbers: how far the mean moved and how far the median moved (after minus before).
3. `middle_half(values)`: return three numbers: the 25th percentile, the 75th percentile, and the IQR (the distance between them).
4. `standard_deviation(values)`: work it out in the four steps from the lesson. Don't use `.std()` or `.var()`.
5. `loan_sizes(loans)`: a DataFrame with one row per product and the columns `loans` (how many), `mean`, `median` and `std` of the `principal`, rounded to whole rupees.
6. `average_loan(branch_table)`: each row is a branch, with the columns `loans` (how many) and `average` (its average loan). Return the average loan of the whole company. A branch with 385 loans must count for more than a branch with 17.
7. `late_days_summary(emis)`: the manager asks "How late do people pay?" Look only at EMIs that were paid (`paid_on` is not missing). Days late is `paid_on` minus `due_date`, and it is negative when someone pays early. Return a dictionary with:
   - `mean_all`: the mean days late of all paid EMIs, 1 decimal
   - `percent_late`: the percent of paid EMIs paid after the due date, 1 decimal
   - `median_when_late`: the median days late of only the late ones
   - `mean_when_late`: the mean days late of only the late ones, 1 decimal

## Test it

```bash
pytest stats/01_averages
```

Only the first test runs at the start. When it passes, open `test_averages.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `return a, b` gives back two values at once.
- `pd.concat([values, pd.Series([new])])` makes a Series with one more number.
- In task 6, average times number of loans gives you the total money of one branch.
- In task 7, turn both dates into real dates first. A difference of two dates has `.dt.days`.
