# 09 DAX

The regional manager of Luit Finance sends you short questions all week. Build the measures once, and every answer is a click away.

Use the Power BI file you made in the last two lessons, with the seven relationships in place. Build the measures you need, put each one in a Card, and set the filter the question asks for with a slicer. Then type the number you see into `answers.csv`.

Paste your formulas into `measures.txt` too. The test doesn't read that file, but your reviewer on GitHub will.

**No Power BI?** Answer with Tableau Public, or with pandas and the CSV files in `data/luit`. The numbers must be the same.

Clear every slicer before you start a new question. "Lent" always means the sum of `principal` in `loans`, and the month is always the month in `disbursed_on`. A branch's state is `state` in `branches`.

1. No filter. How many loans are there?
2. Branch is Tezpur. How many rupees were lent in total?
3. Product is phone. What is the average loan, in rupees? Divide the total lent by the number of loans. Round to the nearest rupee.
4. Channel is app. What is the approval rate in percent? Divide the approved applications by all applications. Give 2 decimals, like `45.67`.
5. Branch state is Assam, and no slicer on product. How many rupees were lent for bikes? Put the product inside the measure.
6. Month is `2026-06`. How many rupees were lent in 2026 up to the end of that month?
7. Month is `2026-06`. By how many percent did lending change from the month before? Give 1 decimal, and a minus sign if it fell.
8. Month is `2026-11`. The manager wants to visit the branch where lending fell by the most rupees since the month before, but only among branches that opened before 2026. A new branch is a different story. Write the branch name.

Whole numbers can be typed with or without commas. If a card shows `6.48M`, that is not exact enough. Hint 1 helps.

## Test it

```bash
pytest stats/09_dax
```

Only the first test runs at the start. When it passes, open `test_dax.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- To see the full number in a card, select it, open the Format pane, and set the display units of the value to None.
- Question 5 needs `CALCULATE` with one filter.
- For questions 6 and 7 the slicer must use `Month` from the `Dates` table, not a date from `loans`.
- For question 8, put `branch_name` and your measures in a Table, and look at `opened_on` as well.
