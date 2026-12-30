# 14 Choosing charts

Your manager at Luit Finance has five questions, and one chart from a colleague that makes the branches look very different. Pick the right chart for each question, then repair the colleague's chart.

## Part 1: which chart?

Write one word per question in `answers.csv`. Allowed words: `bar`, `line`, `histogram`, `scatter`, `number` (no chart is needed, one number says it).

1. How many loans did each of our 8 branches give out?
2. How has the number of applications changed, month by month, since January 2025?
3. How are the monthly incomes of our 1,803 customers spread out? Are most of them near the middle?
4. Do customers with a higher income take bigger loans?
5. How much money is still outstanding today, in total?

## Part 2: repair a chart

`fix_chart.py` holds one function, `bike_loan_chart(loans, branches)`. It runs, but it misleads. Keep the averages as they are and change how they are shown.

6. Start the y-axis at zero.
7. Sort the bars from highest to lowest, and use one colour for all of them.
8. Write a true, calm title that contains the word `bike`. Name the x-axis, and write a y label that contains `rupees`.

Look at the chart before and after in a notebook. What did you believe before, and what do you believe now?

## Test it

```bash
pytest python/14_choosing_charts
```

Only the first test runs at the start. When it passes, open `test_choosing_charts.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- Ask what is on the x-axis: names of groups, time, or a number cut into steps?
- "Do two numbers move together?" has its own chart.
- If you sort the table before drawing, names and bars stay together.
- Only one line in the function decides where the axis starts.
