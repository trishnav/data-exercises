# Where does the money go?

A student in Guwahati gets ₹26,000 from home on the first day of every month, and wants to know why so little is left at the end. I cleaned one year of their bank statement (December 2025 to November 2026) and sorted every payment into a category. The student and the statement are invented.

![Bar chart of spending by category. Rent and food take 44% of all spending.](chart.png)

## What I found

In the year, ₹317,050 came in and ₹294,497 went out. That leaves ₹22,553, or about ₹1,880 a month.

1. **Food costs almost as much as the room.** Food took ₹63,994 and rent took ₹66,000. Together they are 44% of all spending.
2. **The canteen isn't the problem.** Domino's, KFC, Zomato and Swiggy took ₹58,973, which is 92% of the food money. The campus canteen and the tea stall had 116 payments and cost only ₹5,021.
3. **Two months cost more than came in.** They were April 2026 (₹28,221 out, ₹26,500 in) and July 2026 (₹28,320 out, ₹26,200 in). In July, shopping alone took ₹7,447, twice its monthly average of ₹3,703.

## My advice

Skip one in four orders from Domino's, KFC, Zomato and Swiggy. There were 207 orders in the year, about 17 a month, at ₹285 each on average. Four fewer orders a month save about ₹1,140 a month, as long as the replacement is a canteen meal at about ₹60. With those meals counted, the saving is about ₹900.

## How I cleaned the data

| Step | Rows left |
|---|---|
| Raw file | 860 |
| Removed repeated payments (same `Txn ID`) | 851 |
| Removed failed payments | 842 |

- Dates came in three formats, always with the day first. I imported them as text and built real dates.
- I removed rupee signs and commas from the amounts.
- I removed `UPI-` and the three-digit numbers from the merchant names and made them all capitals. That left 31 merchants and people.

## What I assumed

- The petrol pump counts as Travel, and IRCTC counts as train tickets, although it can also sell food.
- Big Bazaar counts as Groceries, although it also sells other things.
- Payments to friends and to Mom are a category of their own. I didn't subtract the money they sent back.

## Files

- `upi_statement.csv`: the raw statement.
- `where-does-the-money-go.xlsx`: the workbook with live formulas. The sheets are `raw`, `categories`, `clean` and `summary`. The `clean` sheet keeps all 860 rows and marks the ones that count with 1 in the column `keep`, so you can see what was left out. The `summary` sheet is built with `SUMIFS` and gives the same table as a pivot table.
- `upi_clean.csv`: the 842 clean rows.
- `categories.csv`: the category of every merchant.
- `chart.png`: the chart above.
