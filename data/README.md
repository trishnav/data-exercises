# The data

Everything you need is here. You never have to use your own bank statement or any personal data.

| Folder | What it is | Where it comes from |
|---|---|---|
| `luit/` | The books of Luit Finance, a small lender with 8 branches: branches, customers, applications, loans and EMIs. `luit.db` holds the same five tables as a SQLite database. `customers_raw.csv` is the messy version, for cleaning practice. `reminder_test.csv` is an experiment with payment reminders. | Invented for this course. No real person is in it. |
| `upi/` | One year of a student's bank statement, messy on purpose. | Invented for this course. |
| `olist/` | About 100,000 real orders from a Brazilian online marketplace, 2016 to 2018. | [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), licence [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Changed here: files renamed, the text of the reviews and the map locations left out. Not for commercial use. |
| `bank/` | 41,188 phone calls by a Portuguese bank, 2008 to 2010. | [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) by S. Moro, P. Rita and P. Cortez, UCI Machine Learning Repository, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changed here: file renamed, commas instead of semicolons. |

Dates in the Luit tables are written year-month-day, such as `2026-05-31`. Money is in rupees, except `monthly_target_lakh` (1 lakh is 100,000).
