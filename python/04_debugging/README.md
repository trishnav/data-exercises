# 04 Debugging

A colleague left the company and left you these two files. Nothing works. Find each bug, fix it, and change as little as you can. Most fixes touch one line.

Before you fix a function, make it fail and read the message. The file `broken.py` has one example call for each function at the bottom:

```bash
python python/04_debugging/receipt.py
python python/04_debugging/broken.py
```

Python stops at the first error. Fix it, run the file again, and you meet the next one.

1. `receipt.py` does not even start. Fix it so that `receipt("Hiren Roy", 4910)` returns `"Received ₹4910 from Hiren Roy"`.
2. `total_due(instalments)` should return the sum of a list of numbers.
3. `loan_line(loan_id, principal)` should return text like `"Loan 18: ₹79000"`.
4. `customer_city(customer)` should return the city of a customer. Customers are dictionaries with the same keys as the columns in `data/luit/customers.csv`.
5. `average_amount(texts)` should return the average of amounts written as text, like `"1,132.00"`. An empty text means no amount was written, so leave it out of the average.
6. `count_late(days_late)` gives no error, but the answer is wrong. It should return how many numbers in the list are above 0.
7. `worst_branch(late_share)` gives no error either. It gets a dictionary of branch names with the percentage of instalments paid late, and should return the name of the branch with the highest. The manager will send help to that branch, so it matters. Set a breakpoint inside the loop and watch the variables change.

## Test it

```bash
pytest python/04_debugging
```

Only the first test runs at the start. When it passes, open `test_broken.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Read the last line first, then the line number above it.
- For a KeyError, print the dictionary and compare its keys with the key in the code.
- For questions 6 and 7, follow a list of three values by hand and write down each variable after every turn of the loop.
