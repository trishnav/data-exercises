# 03 Commit messages

Someone at Luit Finance has to read the history of your project next month. For each question, pick the message that helps them most. Write the letter (`A`, `B` or `C`) after the comma in `answers.csv`. Leave the first line of the file as it is.

1. You added a file with the branch list.
   - A: `stuff`
   - B: `Add list of branches`
   - C: `file`
2. You fixed a wrong opening date for Tezpur.
   - A: `Fix opening date of Tezpur branch`
   - B: `fixed it finally!!!`
   - C: `Update`
3. Which one is written as a command, the usual style for Git?
   - A: `Added chart of loans per branch`
   - B: `Adding chart of loans per branch`
   - C: `Add chart of loans per branch`
4. You removed rows that appeared twice in the customer file.
   - A: `Change customers.csv`
   - B: `Remove duplicate rows from customer file`
   - C: `Remove duplicate rows from customer file because I noticed when I was counting that some of the people were there two times and that made the total wrong`
5. You fixed a typing mistake in the README **and** added a new query. Nothing is committed yet. What is best?
   - A: One commit: `Fix typo and add query and other changes`
   - B: One commit: `Work from Monday`
   - C: Two commits: `Fix typo in README` and `Add query for late payments`
6. The report left out loans from Itanagar, because that branch opened in October 2026 and has too few loans to compare. The title is `Leave Itanagar out of branch comparison`. Which body is most useful?
   - A: `Changed line 14 of the query.`
   - B: `The branch opened in October 2026, so it has too few loans to compare fairly.`
   - C: `The manager will like this more.`
7. Next month the total number of loans in the report looks too small. You search the history for the commit that caused it. Which message should you open first?
   - A: `Fix spelling in chart title`
   - B: `Add README with setup steps`
   - C: `Keep only loans from approved phone applications`

## Test it

```bash
pytest git/03_commit_messages
```

Only the first test runs at the start. When it passes, open `test_commit_messages.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

Make this exercise's own commits good ones too. Try one commit after question 4 and one at the end.

## Hints

- Finish this sentence with the message: "If I apply this commit, it will ...". The good ones fit.
- The change itself shows *what* line changed. A body is for *why*.
- For the last question, ask which change can make a count go down.
