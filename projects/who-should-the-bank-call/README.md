# Who should the bank call?

A bank phones thousands of customers to sell a term deposit, and almost nine out of ten say no. This project looks for the customers who are most likely to say yes, so the bank can call them first.

**Answer:** call customers who said yes before, students and retired people first. In 2009 and 2010, 50% of them said yes, against 24.5% of all customers. Stop after five calls to the same person. The one-page version is in [memo.md](memo.md).

![Two of three customers who said yes before say yes again](charts/3_earlier_campaign.png)

## What is in here

- `analysis.ipynb`: the notebook, from the first look to the call list
- `charts/`: the six charts as images
- `memo.md`: the recommendation for the manager

## Three traps in this data

- `duration` is known only after the call, so it can't help to choose whom to call.
- `pdays` is 999 for "not called before", and it is wrong for 4,110 customers. `poutcome` is safer.
- The bank called most people in 2008, a bad year. A comparison of months or contact types mixes that in, so I compare inside each period.

## Run it

```bash
pip install pandas matplotlib notebook
jupyter notebook analysis.ipynb
```

The notebook reads `../../data/bank/bank_calls.csv`, the copy inside the `data-exercises` repository.

## Data

Moro, S., Rita, P. and Cortez, P. (2014). [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing). UCI Machine Learning Repository. https://doi.org/10.24432/C5K306. License: CC BY 4.0. The data is unchanged. Only the file name and the separator (now a comma) are different.
