# 03 Lookups

The loans table of Luit Finance only stores id numbers. People don't talk in id numbers. Bring in the names of branches and customers so the table can answer real questions.

Import `loans.csv`, `branches.csv` and `customers.csv` from `data/luit/` into one workbook, each on its own sheet. For question 5 also import `call_list.csv` from this folder. Add new columns to the loans sheet as you need them, and type the results into `answers.csv`.

1. Which branch gave the loan with `loan_id` 500? Type the `branch_name`.
2. In which city does the customer with `loan_id` 1000 live?
3. How many loans went to customers with the occupation `farmer`?
4. How much money (`principal`) did the branches in the state of Assam lend in total? Use the state of the branch, not of the customer.
5. The call centre sent `call_list.csv`, but some customer ids were typed wrong and don't exist in the customers table. How many of the 40 ids don't exist?
6. How many of the 8 branches lent less than their target in October 2026? Compare the principal of loans disbursed in October 2026 with `monthly_target_lakh`. One lakh is 100,000.
7. Which branch reached the highest percent of its target in October 2026? Type the `branch_name`.

## Test it

```bash
pytest spreadsheets/03_lookups
```

Only the first test runs at the start. When it passes, open `test_lookups.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- In question 2 you need two steps: from the loan to the customer id, then from the customer id to the city.
- For question 4, a new `state` column on the loans sheet turns the question into a `SUMIFS`.
- For questions 6 and 7, work on the branches sheet. "October 2026" is two conditions: on or after 1 October, and before 1 November.
- A branch that lent nothing in that month also missed its target.
