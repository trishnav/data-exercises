# 02 Filtering

The managers at Luit Finance never want the whole table. They want the few rows they must act on today. The database is `data/luit/luit.db`.

Open `filtering.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The state head for Assam is planning visits. Show every column of the branches in Assam.
2. We are inviting our highest earners to a talk about saving money. Show the `full_name` and `monthly_income` of every customer who earns 60,000 or more a month.
3. The app team wants to study its phone loan requests. Show the `app_id` and `amount_asked` of applications where the product is `phone` and the channel is `app`.
4. The team is planning a customer day for three cities. Show the `full_name` and `city` of customers who live in Jorhat, Tezpur or Sivasagar. Use `IN`.
5. The accountant is checking October. Show the `loan_id`, `product` and `principal` of every loan with a `disbursed_on` date in October 2026, first and last day included.
6. Someone called about a loan. The line was bad, and the clerk only caught the surname, Das. Show the `customer_id`, `full_name` and `city` of every customer whose name ends with a space and then `Das`.
7. The Guwahati manager wants to look again at unusually large requests. Show the `app_id`, `product`, `amount_asked` and `status` of applications at branch 1, applied for on or after 1 July 2026, that are either a phone loan of more than 28,000 or a personal loan of more than 120,000.

## Test it

```bash
pytest sql/02_filtering
```

Only the first test runs at the start. When it passes, open `test_filtering.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Text and dates go inside single quotes. Numbers don't.
- `BETWEEN` includes both ends.
- In `LIKE`, the `%` sign stands for any text, even no text at all.
- In question 7, put the two "either, or" parts inside one pair of brackets.
