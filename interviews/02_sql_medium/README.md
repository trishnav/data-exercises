# Interview 02: Medium SQL

The second round. Same database, harder questions. Each one is a pattern that comes back in many interviews with other table names.

**Time target: 75 minutes for all 8.** Set a timer. Write in `sql_medium.sql`. Before you type, say out loud what one row of the result means. If you are stuck for 12 minutes, leave the question and come back.

1. For each occupation, find the second highest monthly income. Equal incomes count as one amount. Return `occupation` and `second_highest`, one row for each occupation.
2. For each state, find the two cities with the most customers. Return `state`, `city` and `customers`, ordered by state (A to Z), then by the most customers.
3. Some customers applied several times. Take only the newest application of each customer. If two have the same date, the higher `app_id` is newer. How many customers stand at each status? Return `status` and `customers`.
4. For each month of 2026, how many applications came in, and how did that change from the month before? Return `month` (like `2026-01`), `applications` and `change_pct` (percent, 1 decimal), oldest month first. January must be compared with December 2025.
5. Marketing wants to call old borrowers who went quiet: customers who got a loan before 2026 and have not applied for anything since 1 January 2026. Count them for each state they live in. Return `state` and `customers`.
6. The treasurer wants to know how much of Luit's cash is out with customers. For each month, return `month` (like `2025-02`), `lent` (principal of the loans paid out in that month), `collected` (instalment money that came in during that month, by `paid_on`) and `cash_out` (everything lent so far minus everything collected so far). Oldest month first. In January 2025 nothing was collected, so show 0 there.
7. A loan is in trouble when three instalments in a row are unpaid (`paid_on` is empty). For each branch, how many different loans have this at least once? Return `branch_name` and `loans`, the most loans first.
8. The director asks: "How much of the money still owed to us sits in our biggest branches?" Return `branch_name`, `outstanding` (total), `share_pct` (percent of all outstanding money) and `running_pct` (this branch and all bigger ones together). Both percents have 1 decimal. Biggest branch first.

## Test it

```bash
pytest interviews/02_sql_medium
```

Finish on the clock first and check the results by eye. Then run the tests. Only the first one runs at the start: delete the `@pytest.mark.skip` line above the next test each time one passes. You're done when all 8 pass and nothing is skipped.

## Hints

- Questions 1 to 3: a window function can't go in `WHERE`. Put it in a CTE and filter in the next step.
- Question 4: if you filter to 2026 too early, January has nothing before it.
- Question 6: loans and instalments live in different tables. Get one row for each month from each table first, and join after that.
- Question 7: `LAG(paid_on, 2)` looks two rows back. On the first two instalments of a loan there is nothing to look back at, and that also gives NULL.
- Question 8: `SUM(...) OVER ()` with empty brackets adds up all rows and keeps every row.
