# 01 First look

Luit Finance is a small (invented) lender in the North East. It is your first week, and you want to know the branch list and the customer list before anyone asks you about them.

Import `data/luit/branches.csv` and `data/luit/customers.csv` into Google Sheets or Excel. Find the answers there, by looking, sorting and filtering. You need no formulas. Then open `answers.csv` from this folder in your code editor and type each answer after the comma.

1. How many branches are in the branches table? Don't count the header row.
2. How many columns does the customers table have?
3. How many customers are in the customers table?
4. In the customers table, before you sort anything, what is in cell B201? Type the full name.
5. How many customers live in the city of Tezpur?
6. Which customer has the highest monthly income? Type the full name.
7. The Siliguri branch wants to offer a bigger loan to safe customers. How many customers live in the city of Siliguri, have the occupation `salaried`, and have a bureau score of 750 or more?

## Test it

```bash
pytest spreadsheets/01_first_look
```

Only the first test runs at the start. When it passes, open `test_first_look.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- The header sits in row 1, so the last row number is always one more than the number of customers.
- Did you sort before question 4? Undo the sort, or sort by `customer_id` from smallest to largest.
- Question 7 needs three filters switched on at the same time.
- A count that looks too big often means that a filter from an earlier question is off, and one that looks too small means it is still on.
