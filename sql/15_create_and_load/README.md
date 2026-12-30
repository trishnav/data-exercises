# 15 Create and load

Luit Finance sends field officers to visit customers whose instalments are late. Nobody keeps a record of the visits, so you will build the tables for it.

Write the SQL in `field_visits.sql`, one statement under each `-- Q` line. The test makes an empty database in memory, turns on the foreign key check, and runs your statements in order. Your files on disk are never changed, so you can't break anything.

1. Create a table `officers` with these columns, in this order: `officer_id` (INTEGER, the primary key), `officer_name` (TEXT, must never be empty, so NOT NULL) and `branch_id` (INTEGER).
2. Create a table `visits` with these columns, in this order: `visit_id` (INTEGER, the primary key), `officer_id` (INTEGER), `loan_id` (INTEGER), `visited_on` (TEXT) and `amount_collected` (INTEGER). Make `officer_id` a foreign key that points at `officers`.
3. Insert three officers with one statement: 1 Bhaskar Kalita at branch 1, 2 Rimi Das at branch 2, 3 Tapan Boro at branch 4.
4. Insert two visits with one statement. Visit 1: officer 1, loan 18, on 2026-10-01, collected 500. Visit 2: officer 3, loan 999, on 2026-10-01, collected 9999.
5. Rimi Das (officer 2) has moved to branch 3. Update her row, and only her row.
6. Visit 2 was only a test. Delete it, and only it.
7. Open `load_csv.py`. The script is finished except for one line. Fill in `INSERT_VISIT` with an INSERT statement for the `visits` table that has a `?` for each of the five values. The test then uses it to load `visits.csv`.
8. The question the manager asked: how much did each officer collect? Return `officer_name`, `visits` (how many visits) and `collected` (total rupees). Officers with no visits must appear with 0 and 0. Order by `collected`, highest first.

You can also run the script yourself. It makes `field_visits.db` in this folder from your statements 1 to 6, loads the CSV, and prints how many visits the table has:

```bash
python sql/15_create_and_load/load_csv.py
```

Open the new file with the SQL tool you already use and look at your tables. Delete the `.db` file before you commit.

## Test it

```bash
pytest sql/15_create_and_load
```

Only the first test runs at the start. When it passes, open `test_field_visits.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. Each test builds on the statements before it. You're done when all 8 pass and nothing is skipped.

## Hints

- Every column in CREATE TABLE is a name, then a type, then any rule. Commas go between columns, with none after the last.
- In questions 5 and 6, write the WHERE first, then the rest of the statement.
- For question 8, which table must be on the left so that nobody disappears? And what does SUM give when there is nothing to add?
