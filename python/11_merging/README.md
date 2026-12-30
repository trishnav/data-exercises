# 11 Merging DataFrames

The facts you need are in different tables. Bring them together without losing rows and without counting anything twice.

Open `merging.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `add_branch_name(loans, branches)`: return every loan with `branch_name` as a new last column. A loan whose branch isn't in the list stays, with a missing name. Keep the order of the loans.
2. `without_loan(customers, loans)`: return the customers who have no loan. Columns: `customer_id`, `full_name`. Sorted by `customer_id`.
3. `add_customer_city(loans, customers)`: return every loan with the customer's `city` as a new last column. Keep the order of the loans. If a `customer_id` appears twice in `customers`, pandas must stop with a `MergeError`.
4. `paid_per_loan(loans, emis)`: return one row for each loan. Columns: `loan_id`, `principal`, `total_paid` (the sum of `amount_paid`, or 0 when the loan has no EMI yet). Keep the order of the loans.
5. `order_money(items, payments)`: orders from the Olist shop. One order can have several items and several payments. Return one row for each order that is in both tables. Columns: `order_id`, `items_total` (the sum of `price` plus `freight_value`), `paid_total` (the sum of `payment_value`). Round both to 2 decimals. Sorted by `order_id`.
6. `match_payments(books, bank)`: both tables have the columns `ref` and `amount`, and each `ref` appears once in a table. Return one row for each `ref` in either table. Columns: `ref`, `result`. The result is `matched` when the amounts are equal, `amount differs` when they are not, `missing in bank` or `missing in books`. Sorted by `ref`.
7. `branch_report(branches, applications, loans)`: the report for the head office. Every branch must be there, also one with no business. Columns: `branch_name`, `applications` (how many), `loans` (how many), `principal` (total lent). Write 0 where there is nothing. Highest `principal` first, and when two are equal, by `branch_name` from A to Z.

## Test it

```bash
pytest python/11_merging
```

Only the first test runs at the start. When it passes, open `test_merging.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Take only the columns you need from the second table before you merge.
- For question 3, `validate` does the checking. You don't have to raise the error yourself.
- In questions 4, 5 and 7, bring each table to one row per key first, then merge.
- If a total is too big, compare the number of rows before and after the merge.
