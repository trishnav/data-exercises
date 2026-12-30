"""Your first model: from the size of a loan to its EMI. Look at README.md for the details."""
import pandas as pd
from sklearn.linear_model import LinearRegression


# Q1
def pick_features(table):
    """Return the feature `principal` as a table with one column."""
    return table[["principal"]]


# Q2
def pick_label(table):
    """Return the label `amount_due` as one column."""
    return table["amount_due"]


# Q3
def train(table):
    """Return a LinearRegression model that has learned from the table."""
    model = LinearRegression()
    model.fit(pick_features(table), pick_label(table))
    return model


# Q4
def predict_emi(model, principal):
    """Return the predicted EMI for one loan, as a whole number."""
    new = pd.DataFrame({"principal": [principal]})
    return int(round(model.predict(new)[0]))


# Q5
def predict_many(model, principals):
    """Return a list with the predicted EMI for each loan, as whole numbers."""
    new = pd.DataFrame({"principal": principals})
    return [int(round(emi)) for emi in model.predict(new)]


# Q6
def bike_loans(loans, emis):
    """Return principal and amount_due for the bike loans that run for 18 months."""
    bikes = loans[(loans["product"] == "bike") & (loans["tenure_months"] == 18)]
    first = emis[emis["emi_no"] == 1]
    return bikes.merge(first, on="loan_id")[["principal", "amount_due"]]


# Q7
def biggest_loan(model, budget):
    """Return the biggest loan, in whole thousands up to 150000, whose predicted EMI fits the budget."""
    best = 0
    for principal in range(1000, 151000, 1000):
        if predict_emi(model, principal) <= budget:
            best = principal
    return best
