"""Train the final model, print how good it is, and price one example area. Run it with: python price.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, PolynomialFeatures, StandardScaler

DATA = Path(__file__).parent / "../../data/houses/california_houses.csv"
LABEL = "median_house_value"
NUMBERS = ["longitude", "latitude", "housing_median_age", "median_income",
           "log_households", "log_rooms_per_home", "log_people_per_home", "log_bedrooms_per_room"]
WORDS = ["ocean_proximity"]


def add_columns(houses):
    """Return a copy with ratios instead of totals. Each row uses only its own values."""
    out = houses.copy()
    out["log_households"] = np.log(out["households"])
    out["log_rooms_per_home"] = np.log(out["total_rooms"] / out["households"])
    out["log_people_per_home"] = np.log(out["population"] / out["households"])
    out["log_bedrooms_per_room"] = np.log(out["total_bedrooms"] / out["total_rooms"])
    return out


def build_model():
    """Return the pipeline that won on the validation rows."""
    numbers = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                            PolynomialFeatures(2, include_bias=False), StandardScaler())
    words = OneHotEncoder(handle_unknown="ignore")
    return make_pipeline(ColumnTransformer([("numbers", numbers, NUMBERS), ("words", words, WORDS)]), Ridge(alpha=10))


if __name__ == "__main__":
    houses = add_columns(pd.read_csv(DATA))
    rest, test = train_test_split(houses, test_size=0.2, random_state=42)
    model = build_model().fit(rest[NUMBERS + WORDS], rest[LABEL])
    guess = [rest[LABEL].mean()] * len(test)
    print(f"Baseline, always the mean: off by {mean_absolute_error(test[LABEL], guess):,.0f} dollars")
    print(f"Our model:                 off by {mean_absolute_error(test[LABEL], model.predict(test[NUMBERS + WORDS])):,.0f} dollars")

    area = pd.DataFrame({
        "longitude": [-118.3], "latitude": [34.1], "housing_median_age": [40], "total_rooms": [2000],
        "total_bedrooms": [450], "population": [1100], "households": [420], "median_income": [4.5],
        "ocean_proximity": ["<1H OCEAN"],
    })
    print(f"An example area in Los Angeles: about {model.predict(add_columns(area)[NUMBERS + WORDS])[0]:,.0f} dollars")
