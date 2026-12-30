"""Turn a real table into numbers a model can use. Look at README.md for the details."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMBERS = ["monthly_income", "bureau_score"]
WORDS = ["product", "occupation", "channel"]


# Q1
def missing_columns(table):
    """Return a list with the names of the columns that have missing values."""
    return list(table.columns[table.isna().any()])


# Q2
def fill_from_train(train, test, column):
    """Return copies of both tables with the gaps filled with the median of train."""
    train, test = train.copy(), test.copy()
    middle = train[column].median()
    train[column] = train[column].fillna(middle)
    test[column] = test[column].fillna(middle)
    return train, test


# Q3
def scale_from_train(train, test, column):
    """Return copies of both tables with the column scaled by the mean and spread of train."""
    train, test = train.copy(), test.copy()
    mean, spread = train[column].mean(), train[column].std(ddof=0)
    train[column] = (train[column] - mean) / spread
    test[column] = (test[column] - mean) / spread
    return train, test


# Q4
def category_columns(table, column, categories):
    """Return a copy with one 0 or 1 column for each category, and without the old column."""
    out = table.copy()
    for category in categories:
        out[f"{column}_{category}"] = (out[column] == category).astype(int)
    return out.drop(columns=column)


# Q5
def build_prepare(numbers, words):
    """Return a ColumnTransformer that fills and scales the numbers and one-hot encodes the words."""
    return ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
        ("words", OneHotEncoder(handle_unknown="ignore"), words),
    ])


# Q6
def build_model(numbers, words):
    """Return one pipeline: the preparation, then a LinearRegression."""
    return make_pipeline(build_prepare(numbers, words), LinearRegression())


# Q7
def amount_report(applications, customers):
    """Return the test errors of the baseline and of the model for amount_asked."""
    table = applications.merge(customers, on="customer_id")
    train, test = train_test_split(table, test_size=0.2, random_state=42)
    model = build_model(NUMBERS, WORDS).fit(train[NUMBERS + WORDS], train["amount_asked"])
    guess = [train["amount_asked"].mean()] * len(test)
    return {
        "baseline": round(mean_absolute_error(test["amount_asked"], guess)),
        "model": round(mean_absolute_error(test["amount_asked"], model.predict(test[NUMBERS + WORDS]))),
    }


# Q8
def expected_cash(model, new):
    """Return the total amount we expect these people to ask for, as a whole number."""
    return int(round(model.predict(new[NUMBERS + WORDS]).sum()))
