# 09 Cleaning data

`data/luit/customers_raw.csv` is the customer list as the branches typed it. It has 1,827 rows, but Luit Finance has only 1,803 customers. Write small cleaning functions, then use them together to repair the file.

Open `cleaning.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `clean_names(names)`: `names` is a Series. Return it with no spaces at the ends and with a capital at the start of each word.
2. `clean_cities(cities)`: do the same for a Series of cities. Then the old spelling `Gauhati` must become `Guwahati`.
3. `to_number(amounts)`: a Series of text such as `₹1,250.00`. Return a Series of numbers. Missing values stay missing, and text that is no number becomes missing too.
4. `fix_income(customers)`: some clerks typed the yearly income. Return a copy where every `monthly_income` of 100000 or more is divided by 12. Use `//` so that it stays a whole number.
5. `fill_scores(customers)`: return a copy with a new last column `score_missing`, which is `True` where `bureau_score` was missing. Then fill the missing scores with the median of the scores in the table.
6. `drop_repeats(customers)`: two rows are the same person when `full_name`, `city`, `monthly_income` and `joined_on` are all equal. Keep only the row with the lowest `customer_id`. Return every column, sorted by `customer_id`.
7. `clean_customers(raw)`: the whole job. Clean the names and the cities, fix the incomes, and remove the repeats. Leave missing scores missing. Return every column, sorted by `customer_id`. The test compares your result with the clean list, `customers.csv`.

## Test it

```bash
pytest python/09_cleaning
```

Only the first test runs at the start. When it passes, open `test_cleaning.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Before you write question 7, load the raw file and look for each problem yourself.
- `drop_duplicates` keeps the first row it meets. So which order should the rows be in?
- In question 5, make the new column before you fill anything.
- Question 7 can call the functions you already wrote. Think about which step must come last.
