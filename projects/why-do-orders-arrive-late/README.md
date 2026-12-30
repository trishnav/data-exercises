# Why do orders arrive late?

Olist is a marketplace in Brazil where small shops sell to the whole country. Every customer sees a promised delivery day. The head of operations wants to know why some orders miss that day, and what to do first.

I loaded about 100,000 real orders from 2016 to 2018 into SQLite and answered ten questions in SQL. An order counts as late if it was delivered on a day after the promised day.

## What I found

1. **Few orders are late, but the customers who wait give very low scores.** 6,534 of 96,470 delivered orders (6.8%) came late. They have an average review score of 2.26 out of 5. Orders on time have 4.28. After more than a week of delay, the score is 1.69.
2. **Nearly half of the late orders come from three months.** Orders bought in November 2017, February 2018 and March 2018 are 22% of all deliveries and 48% of the late ones. In March 2018, 19.0% were late.
3. **The time is lost on the road, and one route stands out.** Late orders spend 27.9 days with the carrier, and the others 8.0. The seller's part differs by only 3 days. From São Paulo to Rio de Janeiro, 14.1% of orders are late (1,152 of 8,188). Inside São Paulo it is 4.6%.

![Percentage of late orders for each month of purchase, with peaks in November 2017, February 2018 and March 2018](chart.png)

## What I would do first

Start with the route from São Paulo to Rio de Janeiro. Before the next busy season, book extra carrier capacity on it, and show customers in Rio a later promised day while the carriers are behind. In the three peak months, 37% of the orders on this route were late. In the other months it was 7%. To check that it worked, compare the percentage late on this route with the same months of the year before.

## What the data can't tell

The data shows where parcels were slow, and not why. It has no carrier names, and nothing about strikes, holidays or weather. The link between lateness and low scores is strong, but it doesn't prove that the delay is the only reason.

## Run it yourself

1. Download the data (see below), or copy the folder `data/olist` from this repository, into a folder called `data` next to `load_data.py`. The files need the short names used here, such as `orders.csv`.
2. Run `python load_data.py`. It creates `olist.db`.
3. Open `olist.db` in any SQLite tool and run the files in `queries/` in order.

The chart was made in a spreadsheet from the result of `04_late_by_month.sql`. The spreadsheet is `late_by_month.xlsx`.

## Data and licence

Data: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), from Kaggle, under the licence CC BY-NC-SA 4.0. The files were renamed and the text of the review comments was removed. The data files and the database are not part of this project folder.
