"""Find the model that is neither too simple nor too wild. Look at README.md for the details."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler


# Q1
def powers(x, degree):
    """Return a table with the columns x, x squared, and so on up to the degree."""
    pass


# Q2
def split_three(table):
    """Return (train, validation, test) with 60, 20 and 20 percent of the rows."""
    pass


# Q3
def build_model(degree):
    """Return a pipeline: scale, add powers up to the degree, scale again, LinearRegression."""
    pass


# Q4
def errors_by_degree(train, validation, features, label, degrees):
    """Return a table with the columns degree, train and validation."""
    pass


# Q5
def best_degree(errors):
    """Return the degree with the lowest validation error."""
    pass


# Q6
def diagnose(train_error, validation_error, baseline):
    """Return underfitting, overfitting or fine."""
    pass


# Q7
def build_ridge(degree, alpha):
    """Return the same pipeline as in question 3, with Ridge at the end."""
    pass


# Q8
def choose_alpha(train, validation, test, features, label, degree, alphas):
    """Choose alpha on the validation rows and return (alpha, error on the test rows)."""
    pass
