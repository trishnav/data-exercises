# 04 Write a README

A student finished a small project and left its README empty. Write it for them, in `my_readme.md`. Here is all you need to know about the project:

- It is called **Loans by Branch**.
- It asks one question: which branch of Luit Finance gives the most loans?
- The data is `loans.csv` and `branches.csv`. Luit Finance is an invented lender in the North East of India, so no real person is in it.
- The data holds 1,330 loans. Guwahati gave the most, 385. Siliguri came second with 200. Itanagar gave only 17, but it opened in October 2026.
- To run it, you install the packages with `pip install -r requirements.txt` and then run `python count_loans.py`.

Your tasks:

1. Replace the first line with the project's name as a title: one `#`, a space, and the name. The title is the first line of the file.
2. Under the title, write one or two sentences that say what the project is about. Then add four sections with `##` headings, named exactly like this and in this order: `The question`, `What I found`, `The data`, `How to run it`.
3. Under `The question`, write the question in one sentence. End it with a question mark.
4. Under `What I found`, write a list with at least two findings. Each one starts with `- ` and contains a number from the project.
5. Under `The data`, name both files and say that the lender is invented.
6. Under `How to run it`, put both commands in a code block. A code block starts with a line of three backticks and the word `bash`, and ends with a line of three backticks.
7. Read it once more as a stranger. Someone who sees only the number 17 will think Itanagar is a bad branch. Make sure `What I found` also says when it opened, and that no `TODO` is left in the file.

## Test it

```bash
pytest git/04_readme
```

Only the first test runs at the start. When it passes, open `test_my_readme.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

The tests check the shape, not the quality. For the quality, open `my_readme.md` in VS Code and press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd> to see it as GitHub will show it (on a Mac, use <kbd>Cmd</kbd>).

## Hints

- There is always a space after `#`, `##` and `-`.
- Leave an empty line before and after a heading, a list and a code block.
- The three backticks sit alone at the start of the line. The backtick key is often under <kbd>Esc</kbd>.
