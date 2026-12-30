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
    return np.column_stack([x ** power for power in range(1, degree + 1)])


# Q2
def split_three(table):
    """Return (train, validation, test) with 60, 20 and 20 percent of the rows."""
    rest, test = train_test_split(table, test_size=0.2, random_state=42)
    train, validation = train_test_split(rest, test_size=0.25, random_state=42)
    return train, validation, test


# Q3
def build_model(degree):
    """Return a pipeline: scale, add powers up to the degree, scale again, LinearRegression."""
    return make_pipeline(StandardScaler(), PolynomialFeatures(degree, include_bias=False), StandardScaler(), LinearRegression())


# Q4
def errors_by_degree(train, validation, features, label, degrees):
    """Return a table with the columns degree, train and validation."""
    rows = []
    for degree in degrees:
        model = build_model(degree).fit(train[features], train[label])
        rows.append({
            "degree": degree,
            "train": mean_absolute_error(train[label], model.predict(train[features])),
            "validation": mean_absolute_error(validation[label], model.predict(validation[features])),
        })
    return pd.DataFrame(rows)


# Q5
def best_degree(errors):
    """Return the degree with the lowest validation error."""
    return int(errors.sort_values(["validation", "degree"])["degree"].iloc[0])


# Q6
def diagnose(train_error, validation_error, baseline):
    """Return underfitting, overfitting or fine."""
    if train_error > 0.9 * baseline:
        return "underfitting"
    if validation_error > 1.2 * train_error:
        return "overfitting"
    return "fine"


# Q7
def build_ridge(degree, alpha):
    """Return the same pipeline as in question 3, with Ridge at the end."""
    return make_pipeline(StandardScaler(), PolynomialFeatures(degree, include_bias=False), StandardScaler(), Ridge(alpha=alpha))


# Q8
def choose_alpha(train, validation, test, features, label, degree, alphas):
    """Choose alpha on the validation rows and return (alpha, error on the test rows)."""
    best_alpha, best_model, best_error = None, None, None
    for alpha in alphas:
        model = build_ridge(degree, alpha).fit(train[features], train[label])
        error = mean_absolute_error(validation[label], model.predict(validation[features]))
        if best_error is None or error < best_error:
            best_alpha, best_model, best_error = alpha, model, error
    return best_alpha, round(float(mean_absolute_error(test[label], best_model.predict(test[features]))), 1)
