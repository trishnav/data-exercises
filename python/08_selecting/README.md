# 08 Selecting and filtering

The officers of Luit Finance need short lists, not whole tables. Give each of them the right rows and columns.

Open `selecting.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `only_approved(applications)`: return the applications whose `status` is `approved`. Keep every column.
2. `names_in_city(customers, city)`: return the customers of one city. Columns: `customer_id`, `full_name`.
3. `in_cities(customers, cities)`: `cities` is a list. Return the customers who live in any of them. Keep every column.
4. `strong_salaried(customers)`: return the customers whose `occupation` is `salaried` and whose `bureau_score` is 750 or more. Keep every column.
5. `name_contains(customers, text)`: return the customers whose `full_name` contains `text`. Capitals don't matter, so `roy` finds both `Hiren Roy` and `Royan Das`. Keep every column.
6. `add_score_band(customers)`: return a copy with a new last column `band`: `low` for a `bureau_score` below 650, `high` for 750 or more, `medium` for everything between, and `unknown` when the score is missing.
7. `visit_list(loans, products, n)`: a collections officer can visit `n` people and handles only the products in the list `products`. Return the loans with the most money `outstanding`, leaving out loans where nothing is outstanding. Columns: `loan_id`, `customer_id`, `outstanding`. Largest first, and when two are equal, the lower `loan_id` first.

## Test it

```bash
pytest python/08_selecting
```

Only the first test runs at the start. When it passes, open `test_selecting.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Keep the original order of the rows in questions 1 to 6. Filtering does that by itself.
- Put round brackets around each test when you join them with `&`.
- In question 6, give every row one band first and then correct the others with `.loc`.
- If you see `The truth value of a Series is ambiguous`, look for the word `and`.
