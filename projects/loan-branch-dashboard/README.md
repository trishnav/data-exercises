# The branch manager's dashboard

**Did Luit Finance lend what it planned in November 2026, and which branch should the regional manager visit first?**

Luit Finance is an invented lender with 8 branches in the North East of India. The regional manager has one minute on Monday morning, so the answer is one page.

## The answer

- We lent ₹37.4 lakh, 91% of the ₹41 lakh target.
- 3 of 8 branches reached their target. Silchar fell short by the most, ₹2.2 lakh.
- We gave 86 loans, the same as in October, but the average fell from ₹47,930 to ₹43,535.
- Visit Silchar first. The full message is in [note.md](note.md).

![A page with one headline, four numbers and three charts](dashboard_drawn_in_python.png)

This picture was drawn in Python from the real numbers, to show what a finished page can look like. It is not a Power BI screenshot. Your own repository should show a screenshot of your own page.

## Files

| File | What it is |
|---|---|
| `note.md` | The five-sentence note to the regional manager |
| `measures.txt` | The date table and every DAX measure, as text |
| `numbers.sql` | The SQL behind each number on the page |
| `draw_page.py` | Works out the same numbers in pandas and draws the picture |

There is no `.pbix` file here, because this sample was made without Power BI. Yours goes next to your README.

## How the numbers were made

- "Lent" is the sum of `principal` in `loans`, by the month of `disbursed_on`.
- "Target" is `monthly_target_lakh` in `branches`. It is a target for one month.
- "Unpaid" is `amount_due` minus `amount_paid` in `emis`, for every EMI due so far. The last due date in the data is 5 November 2026, so this isn't a number for November alone.
- Every number was worked out twice, once in SQL and once in pandas, and the two agree.

## What this page can't tell you

- One month is a small sample. Silchar gave 9 loans in November, so two large loans would have changed the picture.
- Itanagar opened on 5 October 2026. Its November is only its second month.
- The data shows where lending fell, not why.

## Run it

From the `data-exercises` folder:

```bash
python projects/loan-branch-dashboard/draw_page.py
```
