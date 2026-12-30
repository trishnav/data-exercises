# Interview 01: Easy SQL

This is a mock test. You sit at a laptop, the interviewer gives you the Luit Finance database (`data/luit/luit.db`) and eight questions.

**Time target: 40 minutes for all 8.** Set a timer before you read question 1. Write in `sql_easy.sql`. If you are stuck on a question for 7 minutes, leave it and come back. Try without your old exercises open.

1. How many loans have the product `phone` and a principal above 20,000 rupees? One number, in a column called `loans`.
2. What is the second highest monthly income among customers? Several people share the top income, so look for the second highest *amount*, not the second person. One number, in a column called `second_highest`.
3. The manager thinks some customers were entered twice. List every combination of name and city that appears on more than one row. Return `full_name`, `city` and `copies` (the number of rows).
4. Loans run for a number of months, called the tenure. Which tenures have at least 100 loans and an average principal below 70,000? Return `tenure_months`, `loans` and `average_loan`, rounded to a whole number.
5. Some people start an application and never finish it (status `dropped`). For each product, what percent of applications was dropped? Return `product` and `dropped_pct`, rounded to 1 decimal.
6. How many different customers have a loan from a branch that is in another state than the one they live in? One number, in a column called `customers`.
7. In which cities does Luit have customers but no branch? A branch has the same name as its city. Return `city` and `customers`, the most customers first.
8. The head of sales asks: "People ask us for an amount. How much of it do we really lend them?" Compare the principal of each loan with the amount asked in its application. For each product return `product`, `loans`, `cut_loans` (loans with a principal below the amount asked) and `lent_pct` (total principal as a percent of the total asked for, 1 decimal). Lowest percent first.

## Test it

```bash
pytest interviews/01_sql_easy
```

Finish on the clock first and check the result by eye, because no interviewer gives you a test file. Then run the tests. Only the first one runs at the start: delete the `@pytest.mark.skip` line above the next test each time one passes. You're done when all 8 pass and nothing is skipped.

Write your time in the commit message, for example `Solve easy SQL interview set in 52 minutes`.

## Hints

- Question 3: a condition on a count goes in `HAVING`, not in `WHERE`.
- Question 5: `CASE` inside `SUM` counts only the rows you want. Use `100.0`, not `100`, or the division loses its decimals.
- Question 6: you need three tables. One customer can have several loans.
- Question 8: `app_id` connects a loan to its application. Add up first and divide after.
