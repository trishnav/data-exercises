# 04 Cleaning

Somebody at Luit Finance exported the customer list from an old system, and it came out dirty. City names are spelled in several ways, some customers appear twice, and some incomes are for a year instead of a month.

Import `data/luit/customers_raw.csv`. Keep that sheet as it is, and do your cleaning in new columns or on a copy. Do the questions in order, because each one starts where the last one stopped. Question 8 uses `shop_ledger.csv` from this folder. Type the results into `answers.csv`.

1. How many rows have the city `Gauhati`, the old spelling of Guwahati?
2. Tidy the city column: remove extra spaces, give every city one capital letter at the start, and change `Gauhati` to `Guwahati`. How many rows have the city `Guwahati` now?
3. Some customers were entered twice, with a new `customer_id` and sometimes with the name in capitals. Two rows are the same customer when **every column except `customer_id`** matches after you tidy the names with `PROPER`. Keep the first row of each customer. How many rows did you remove?
4. How many customers in the cleaned table live in `Guwahati`?
5. How many customers in the cleaned table have no bureau score?
6. The branches confirm that no customer earns more than 100,000 a month. Any `monthly_income` above that is really the income of a whole year. How many customers in the cleaned table have this mistake?
7. Divide those yearly incomes by 12. What is the average monthly income of all customers now? Round to the nearest rupee.
8. A small shop keeps its sales in `shop_ledger.csv`, with days written in three formats (the day always comes first) and amounts typed in different ways. The owner asks: "What did I sell in March 2026, in rupees?" Give the total.

## Test it

```bash
pytest spreadsheets/04_cleaning
```

Only the first test runs at the start. When it passes, open `test_cleaning.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For questions 2 and 3, make new columns with the clean text and paste them as values before you remove duplicates.
- In the Remove duplicates window, untick `customer_id`. Also untick any old column you replaced.
- For question 7, an `IF` in a new column can fix the wrong rows and leave the others alone.
- For question 8, import `day` as text. The number of characters in it tells you which of the three formats it is.
