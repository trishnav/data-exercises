# 07 Dates and Text

Luit Finance wants to see its year month by month, and to send messages that start with a first name. The database is `data/luit/luit.db`. The books are complete up to 2026-11-30, so treat that day as "today".

Open `dates_and_text.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The sign maker needs the branch names in capital letters. Show the `branch_id` and the name in capitals, in a column called `sign`.
2. The owner wants to see if business is growing. Count the applications for each month of 2026. Show `month` (like `2026-01`) and `applications`, the earliest month first.
3. A customer can pay up to 7 days after the due date without a fee. For the unpaid EMIs due on 2026-11-05, show the `emi_id`, the `due_date` and the last day without a fee in a column called `last_day`.
4. Customers complain that decisions are slow. For each `channel`, show the average number of days between `applied_on` and `decided_on`, rounded to 1 decimal place, in a column called `avg_days`. Slowest channel first.
5. The Itanagar team is writing messages that start with "Hello" and the first name. For customers who live in Itanagar, show the `customer_id` and a column `greeting`, such as `Hello Pallabi`.
6. Should the call centre work on weekends? For each `channel`, show the number of applications made on a Saturday or a Sunday (`weekend`) and on the other five days (`weekday`).
7. The branch managers have one worry: are more customers paying late? Use the EMIs with a `due_date` in 2026. For each month of the due date, show `month` (like `2026-01`), the number of EMIs due (`due`), the number not paid at all (`unpaid`), the number paid more than 7 days after the due date (`very_late`) and `problem_percent`: unpaid and very late together, as a percent of the EMIs due, rounded to 1 decimal place. Earliest month first.

## Test it

```bash
pytest sql/07_dates_and_text
```

Only the first test runs at the start. When it passes, open `test_dates_and_text.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `strftime('%Y-%m', some_date)` gives the month, and you can group by the name you give it.
- `strftime('%w', some_date)` gives text, not a number: `'0'` is Sunday and `'6'` is Saturday.
- `||` joins two pieces of text. `instr` tells you where the space is.
- For question 7, get `due` and `unpaid` right first. Then add one column at a time.
