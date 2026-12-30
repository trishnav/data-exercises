# Loans by Branch

A small project that counts the loans of Luit Finance, a lender with eight branches, and compares the branches.

## The question

Which branch of Luit Finance gives the most loans?

## What I found

- Guwahati gave the most loans: 385 of 1,330.
- Siliguri came second with 200.
- Itanagar gave only 17, but it opened in October 2026, so it is too early to compare it with the others.

## The data

`loans.csv` has one row per loan and `branches.csv` has one row per branch. Luit Finance is an invented lender, so no real person is in the data.

## How to run it

```bash
pip install -r requirements.txt
python count_loans.py
```
