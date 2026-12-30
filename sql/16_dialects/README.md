# 16 Dialects and indexes

You have joined a team that uses PostgreSQL. A colleague sends you four of their queries, and you need them to run on your SQLite copy, `data/luit/luit.db`. Then you make a slow query faster.

Write your SQL in `dialects.sql`.

1. Rewrite this for SQLite. Return the same two columns.

   ```sql
   SELECT full_name, city
   FROM customers
   WHERE full_name ILIKE '%boro%' AND city ILIKE 'jor%';
   ```

2. Rewrite this for SQLite. Return `month` (text like 2026-05) and `loans`, oldest month first.

   ```sql
   SELECT TO_CHAR(disbursed_on, 'YYYY-MM') AS month, COUNT(*) AS loans
   FROM loans
   GROUP BY TO_CHAR(disbursed_on, 'YYYY-MM')
   ORDER BY month;
   ```

3. Rewrite this for SQLite. Return `loan_id` and `days_late`, sorted by `loan_id`. The date columns have the real type DATE in their database. In yours they are text.

   ```sql
   SELECT loan_id, paid_on - due_date AS days_late
   FROM emis
   WHERE paid_on - due_date > 60
   ORDER BY loan_id;
   ```

4. This query runs in both databases, and it is wrong in both. It should give the percentage of loans in each product that are fully repaid (nothing outstanding), but the decimals are gone. Fix it. Return `product` and `repaid_pct` rounded to 1 decimal, highest first.

   ```sql
   SELECT product, 100 * SUM(CASE WHEN outstanding = 0 THEN 1 ELSE 0 END) / COUNT(*) AS repaid_pct
   FROM loans
   GROUP BY product
   ORDER BY repaid_pct DESC;
   ```

5. `SELECT * FROM emis WHERE loan_id = 100` reads the whole `emis` table to find 18 rows. Write the statement that creates an index called `emis_loan_id` to fix that. The test runs it on a copy of the database in memory and checks the plan before and after.

Now answer these three in `answers.csv`. Write only the answer in the `answer` column.

6. In PostgreSQL, what does `SELECT 7 / 2;` return?
7. In PostgreSQL, how many branches does `SELECT COUNT(*) FROM branches WHERE branch_name LIKE 'g%';` count? There is one branch called Guwahati, and no other branch starts with that letter.
8. The plan of a query on a table with one million rows starts with one word that tells you SQLite reads the whole table. Which word is it?

## Test it

```bash
pytest sql/16_dialects
```

Only the first test runs at the start. When it passes, open `test_dialects.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For questions 1 to 3, first say in one sentence what the PostgreSQL query does. Then write that sentence in SQLite.
- `julianday` turns a text date into a number of days, and two numbers can be subtracted.
- For question 4, look at the types. A whole number divided by a whole number gives what?
