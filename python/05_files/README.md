# 05 Files and CSV

Until now the tests handed you the data. Now you open the files yourself. Write the bodies of the functions in `files.py`.

Every `path` you receive is a `Path` object that points at a file or folder. Open CSV files with `newline=""` and `encoding="utf-8-sig"`.

1. `first_line(path)`: return the first line of a text file, without the line break at the end.
2. `read_rows(path)`: read a CSV and return a list of dictionaries, one per row.
3. `csv_files(folder)`: return the names of all files in the folder that end in `.csv`, in alphabetical order.
4. `total_paid_out(path)`: read a bank statement like `data/upi/upi_statement.csv` and return the sum of its `Paid Out` column as a float. Count only rows whose `Status` is `SUCCESS`. The amounts can contain `₹` and commas, and some cells are empty. Don't remove any other rows.
5. `write_rows(path, rows)`: write a list of dictionaries to a CSV with a header line. Take the column names from the keys of the first row.
6. `branch_report(in_path, out_path)`: the manager wants a small file to open in a spreadsheet. Read `applications.csv`, count for each branch, and write a new CSV with the columns `branch_id`, `applications` and `approved`. Sort the branches by number, 1 first. Use your `read_rows` and `write_rows`.

The tests write their files to a temporary folder, so nothing in `data/` changes.

## Test it

```bash
pytest python/05_files
```

Only the first test runs at the start. When it passes, open `test_files.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- A reader works only while the file is open. Turn it into a list inside the `with` block.
- Everything from a CSV is text. That includes branch numbers.
- An empty text is false in an `if`.
