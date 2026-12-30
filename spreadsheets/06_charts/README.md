# 06 Charts

Luit Finance is preparing a page for its yearly report. You choose the charts, draw them, and check that they are honest.

Import `loans.csv` and `branches.csv` from `data/luit/`. Make a small summary table for each chart first, with a pivot table or formulas. Type the results into `answers.csv`.

1. You want to show the number of loans in each month from January 2025 to October 2026. Which chart type fits best? Type one word: `line`, `bar`, `pie` or `scatter`.
2. Draw that chart. In which month of 2025 were the most loans disbursed? Type the month as year and month number with a dash, like 2025-04.
3. You want to compare the total principal of the 8 branches. Which chart type fits best? Type one word: `line`, `bar`, `pie` or `scatter`.
4. Draw that chart and sort it from the largest to the smallest. Which branch is in third place? Type the `branch_name`.
5. A colleague draws the same bars for Silchar and Jorhat, but starts the axis at 10,000,000 instead of 0. How many times longer does the Silchar bar look than the Jorhat bar? Give 1 decimal.
6. Finish your chart from question 2. Give it a title that says what the reader should notice, name what is counted, and remove what is not needed. Save it in this folder as `chart.png`, and type `chart.png` as the answer.
7. The number of loans per month doubled between January 2025 and October 2026. The director asks: "Did each loan stay the same size?" Compare the average principal of loans disbursed in those two months. By how many percent did it fall? Give 1 decimal, like 12.3.

## Test it

```bash
pytest spreadsheets/06_charts
```

Only the first test runs at the start. When it passes, open `test_charts.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Ask what the reader compares: moments in time, or things in a list?
- In question 5, a bar only shows the part of the number above the start of the axis. Subtract first, then divide.
- Percent change is the difference divided by the **old** value.
- In Google Sheets, use the three dots on the chart, then Download. In Excel for Windows and Mac, right-click the edge of the chart, then Save as Picture. If your Excel has no such option, take a screenshot and save it as a PNG file.
