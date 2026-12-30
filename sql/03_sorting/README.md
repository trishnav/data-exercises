# 03 Sorting, Limiting and Distinct

Luit Finance's managers like short lists: the newest, the largest, the top five. The order of the rows matters in these questions. The database is `data/luit/luit.db`.

Open `sorting.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The owner is writing a short history of the company. Show the `branch_name` and `opened_on` of every branch, the oldest first.
2. The app team is building a drop-down menu. Show each different `occupation` in the customers table once, in A to Z order.
3. The owner wants to thank five customers in person. Show the `customer_id`, `full_name` and `monthly_income` of the five customers with the highest monthly income, the highest first.
4. Marketing wants to know every place we serve. Show each different pair of `state` and `city` in the customers table, sorted by state and then by city.
5. The auditor checks the newest loans first. Show the `loan_id`, `disbursed_on` and `principal` of the ten loans with the latest `disbursed_on`. When two loans have the same date, the higher `loan_id` comes first.
6. Some customers have more than one loan. Count the different customers in the `loans` table. Call the column `borrowers`.
7. The Guwahati manager is calling the customers who owe the most. Her assistant already has the first ten. Show the next ten: the `loan_id`, `customer_id` and `outstanding` of loans at branch 1, the largest `outstanding` first, places 11 to 20. When two are equal, the lower `loan_id` comes first.

## Test it

```bash
pytest sql/03_sorting
```

Only the first test runs at the start. When it passes, open `test_sorting.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `ORDER BY` goes from small to large unless you add `DESC`.
- `DISTINCT` looks at the whole row, so it works on pairs of columns too.
- `OFFSET` says how many rows to jump over before `LIMIT` starts counting.
