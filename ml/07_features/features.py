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
    pass


# Q2
def fill_from_train(train, test, column):
    """Return copies of both tables with the gaps filled with the median of train."""
    pass


# Q3
def scale_from_train(train, test, column):
    """Return copies of both tables with the column scaled by the mean and spread of train."""
    pass


# Q4
def category_columns(table, column, categories):
    """Return a copy with one 0 or 1 column for each category, and without the old column."""
    pass


# Q5
def build_prepare(numbers, words):
    """Return a ColumnTransformer that fills and scales the numbers and one-hot encodes the words."""
    pass


# Q6
def build_model(numbers, words):
    """Return one pipeline: the preparation, then a LinearRegression."""
    pass


# Q7
def amount_report(applications, customers):
    """Return the test errors of the baseline and of the model for amount_asked."""
    pass


# Q8
def expected_cash(model, new):
    """Return the total amount we expect these people to ask for, as a whole number."""
    pass
