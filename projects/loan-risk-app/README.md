# Loan risk app

A bank wants to know which card clients may miss their next payment, early enough to talk to them. This app takes seven facts about a client. It gives the risk, the main reasons in plain words, and a warning about what the model can't know.

It is a learning project. **Do not use it for real decisions about people.**

## The result

On 6,000 clients that the model never saw, it reaches an average precision of 0.55. A model that knows nothing gets 0.22. With the costs we assumed, it costs about 5,900 per client, against 6,665 for the simple rule "stop everyone who is late now" and 11,058 for saying yes to everyone. The simple rule already does most of the work. The model improves on it by 11%.

## Run it

```bash
pip install -r requirements.txt
python train.py
streamlit run app.py
pytest test_app.py
```

`train.py` looks for `data/card_clients.csv` next to it. Inside `data-exercises` it finds the copy in the main data folder. It prints every number on this page and writes `model.joblib`. In this sample the model file is not included, so run `train.py` first. In your own repository, commit the file, because the cloud needs it.

## Files

| File | What it does |
|---|---|
| `loan_model.py` | features, input checks, risk and reasons, without any Streamlit |
| `train.py` | trains, compares, chooses the cutoff, checks the groups, saves the model |
| `app.py` | the page |
| `test_app.py` | tests for the logic and the page |

## The data

I-Cheng Yeh, [Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), UCI Machine Learning Repository, CC BY 4.0. 30,000 clients of a bank in Taiwan in 2005. 22.1% missed the next payment.

We split it into 60% to learn, 20% to choose the model and the cutoff, and 20% for one final test.

## Choices

**Features.** Seven values: credit limit, months late now, months late one month before, number of late months out of six, longest delay, latest bill, last payment. With all 22 columns the score was about the same. Sex, age, marriage and education are not used.

**Model.** Average precision on the validation part:

| | Average precision |
|---|---|
| Share of missed payments (knows nothing) | 0.221 |
| Rule: months late now | 0.415 |
| Logistic regression | 0.518 |
| Boosted trees (chosen) | 0.550 |

**Cutoff.** We assumed that a missed payment costs 50,000 and stopping a good client costs 10,000. The cheapest cutoff on the validation part was 0.18. On the test part it catches 68% of the missed payments, with a precision of 0.39, and stops 39% of all clients. Other costs give another cutoff, so a real bank must put in its own.

## Do the mistakes differ between groups?

Test part, in percent. "Good" clients are those who paid.

| | Clients | Missed a payment | Stopped | Good clients stopped | Missed payments caught |
|---|---|---|---|---|---|
| Men | 2,402 | 23.4 | 38.4 | 29.4 | 67.9 |
| Women | 3,598 | 21.3 | 38.7 | 30.8 | 67.9 |
| 29 and under | 1,912 | 22.3 | 42.1 | 33.7 | 71.0 |
| 30 to 44 | 3,002 | 21.1 | 36.7 | 28.8 | 66.1 |
| 45 and over | 1,086 | 24.5 | 37.7 | 28.0 | 67.3 |

Men and women are close. Good clients under 30 are stopped more often than older ones, by about 5 to 6 points, although age is not in the model. One possible reason is that younger clients have lower credit limits. We did not correct this. Someone who answers for the decision would have to say if it is acceptable.

## Limits

- The data is from 2005, from one bank in one country. It says nothing about clients in India today.
- It holds only people who already had a card. Nobody knows how people who were refused would have paid.
- It predicts one missed payment, not a loan that is never paid back.
- It knows nothing about income, work, illness or bad luck.
- The reasons describe the model. They are not causes. Late months, longest delay and delay now also overlap, so the split between them is rough.
- The costs are our assumption.
- We checked sex and age, but not every group or combination of groups.
