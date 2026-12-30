# 10 Telling the story

Your numbers are right. Now make sure a busy person understands them in ten seconds. All the facts below are real results from Luit Finance's books, January 2025 to November 2026.

| How people applied | Applications | Dropped | Dropped share |
|---|---|---|---|
| app | 655 | 155 | 23.7% |
| branch | 1,116 | 71 | 6.4% |
| partner | 360 | 29 | 8.1% |

"Dropped" means the application ended before Luit decided. The data doesn't say why.

## Part 1: pick the better words

Type one letter per question into `answers.csv`.

1. A line chart shows lending by month. It ends at ₹37.4 lakh in November 2026, down from ₹41.2 lakh in October. Which title?
   - A: Loans disbursed by month
   - B: Lending fell 9% in November, to ₹37.4 lakh
   - C: November was a disaster for lending
2. A bar chart shows the table above. Which title says only what the data shows?
   - A: App applicants are not serious customers
   - B: The app is broken and drives people away
   - C: App applications are dropped far more often: 24%, against 6% at branches
3. A card on the page shows unpaid EMIs. The exact value is ₹14,40,460. Which label and number suit a manager?
   - A: Unpaid EMIs: ₹14.4 lakh
   - B: Delinquent receivables exposure: ₹14,40,460.00
   - C: Total: 1.44M
4. The Itanagar branch opened on 5 October 2026. It lent ₹6.8 lakh in October and ₹3.5 lakh in November, against a target of ₹4 lakh. Which headline is fair?
   - A: Itanagar's lending collapses by half
   - B: Itanagar lent ₹3.5 lakh in its second month, below its ₹4 lakh target
   - C: Itanagar is the weakest branch and needs a new manager
5. Which recommendation can the manager act on tomorrow?
   - A: More analysis of the app is needed
   - B: We should improve the customer experience in the app
   - C: From Monday, ring every applicant who stops halfway in the app, for four weeks, and compare the dropped share

## Part 2: write the memo

Fill in `memo.md` for the head of the app team, about the table above. Keep the shape of the file and replace the empty places.

6. The first line is your headline. It starts with `# `, has at least one number in digits, and is at most 15 words.
7. One line starts with `Recommendation:`. There is only one, and it is one sentence of at least 6 words. It says who should do what, and by when or for how long.
8. The section `## What we do not know` has at least one sentence, and the whole memo is between 60 and 150 words, headline and headings included.

A test can check the shape of a memo, but not whether it is good. Read it aloud before you commit.

## Test it

```bash
pytest stats/10_story
```

Only the first test runs at the start. When it passes, open `test_story.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- A good title is a full sentence with a number. A fair one doesn't guess at causes.
- Write the recommendation first and the headline last.
- `wc -w stats/10_story/memo.md` counts the words.
