import pandas as pd


def load_table(path):
    """Q1: Read the CSV file at `path` and return it as a DataFrame."""
    return pd.read_csv(path)


def table_size(df):
    """Q2: Return (number of rows, number of columns)."""
    return df.shape


def column_average(df, column):
    """Q3: The average of one column, rounded to 2 decimals."""
    return round(float(df[column].mean()), 2)


def count_missing(df, column):
    """Q4: How many values are missing in one column. Return an int."""
    return int(df[column].isna().sum())


def add_yearly_income(customers):
    """Q5: A copy of customers with a new last column yearly_income (monthly_income times 12)."""
    result = customers.copy()
    result["yearly_income"] = result["monthly_income"] * 12
    return result


def biggest_loans(loans, n):
    """Q6: The n loans with the largest principal: loan_id, product, principal."""
    ordered = loans.sort_values(["principal", "loan_id"], ascending=[False, True])
    return ordered[["loan_id", "product", "principal"]].head(n).reset_index(drop=True)


def channel_share(applications):
    """Q7: A Series with each channel's percent of all applications, 1 decimal, biggest first."""
    return (applications["channel"].value_counts(normalize=True) * 100).round(1)
