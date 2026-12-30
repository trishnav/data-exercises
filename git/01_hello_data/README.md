# 01 Hello data

Your first exercise, and a small one on purpose. You will read a failing test, fix the code, and switch the next test on. Every later exercise works the same way.

Open `hello_data.py`. It holds four small functions. A function is a named piece of code, and the value after `return` is what it gives back. You only change what comes after `return`. No other Python is needed.

1. `hello_data` should return the text `Hello, data!`. It returns something else now.
2. `count_branches` should return the number of branches Luit Finance has. Luit is a small invented lender. Open `data/luit/branches.csv` in VS Code and count the branches.
3. `first_branch_city` should return the name of the branch that opened first, as text. The dates are in the `opened_on` column and look like `2024-02-05` (year, month, day).
4. `state_with_most_branches` should return the state that has the most branches, as text.

## Test it

```bash
pytest git/01_hello_data
```

Only the first test runs at the start, and it fails. That is correct: nothing is fixed yet. When it passes, open `test_hello_data.py`, delete the `@pytest.mark.skip` line above the next test, save, and run it again. You're done when all 4 pass and nothing is skipped.

## Hints

- In the test's message, the left side of `==` is what your function gave and the right side is what the test wanted.
- Text needs quotes around it, like `"Jorhat"`. Numbers don't.
- The first line of a CSV file is the header (the column names). It is not a branch.
- Spelling, capitals and commas all count.
