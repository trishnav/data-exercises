# 02 Lists, dictionaries and loops

A bank statement is a list of payments, and each payment is a dictionary. Your functions get a list like this one:

```python
payments = [
    {"shop": "Zomato", "amount": 327.0, "status": "SUCCESS"},
    {"shop": "Rapido", "amount": 94.0, "status": "SUCCESS"},
    {"shop": "Zomato", "amount": 144.0, "status": "FAILED"},
]
```

Write the bodies of the functions in `payments.py`.

1. `total(amounts)`: gets a plain list of numbers and returns their sum. An empty list gives 0.
2. `big_payments(payments, limit)`: return a list of the shop names of payments with an amount above `limit`, in the same order.
3. `successful(payments)`: return a new list with only the payments whose status is `"SUCCESS"`. Don't change the list you were given.
4. `count_by_status(payments)`: return a dictionary with each status and how many payments have it, like `{"SUCCESS": 2, "FAILED": 1}`.
5. `total_by_shop(payments)`: return a dictionary with each shop and the total amount paid there. Count only successful payments.
6. `top_shops(payments, n)`: where does the money go? Return the `n` shops with the highest totals as a list of `(shop, total)` pairs, highest first. Use your `total_by_shop`.

The last test also runs your functions on the 829 payments in `data/upi/upi_statement.csv`. The test reads and cleans the file for you. You will read files yourself in a later lesson.

## Test it

```bash
pytest python/02_lists_and_dicts
```

Only the first test runs at the start. When it passes, open `test_payments.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- Start the counting and adding functions with an empty dictionary, and fill it inside the loop.
- `counts.get(key, 0)` gives 0 the first time you meet a key.
- `sorted` needs `key=` to know which part of each pair to compare.
