"""Mock interview: six pandas questions. Look at README.md for the details."""
import pandas as pd


def second_highest(df, column):
    """Return the second highest different value in a column, or None if there isn't one."""
    values = df[column].dropna().drop_duplicates().sort_values(ascending=False)
    if len(values) < 2:
        return None
    return values.iloc[1]


def all_copies(df, columns):
    """Return every row whose values in `columns` appear on more than one row."""
    return df[df.duplicated(subset=columns, keep=False)]


def missing_from(left, right, key):
    """Return the rows of `left` whose `key` does not appear in `right`."""
    return left[~left[key].isin(right[key])]


def top_n_per_group(df, group, value, n):
    """Return the n rows with the highest `value` in each group."""
    ordered = df.sort_values([group, value], ascending=[True, False])
    return ordered.groupby(group).head(n).reset_index(drop=True)


def month_over_month(df, date_column, value_column):
    """Return one row for each month: month, total, change_pct."""
    months = pd.to_datetime(df[date_column]).dt.strftime("%Y-%m")
    result = df.groupby(months)[value_column].sum().reset_index()
    result.columns = ["month", "total"]
    previous = result["total"].shift(1)
    result["change_pct"] = ((result["total"] - previous) / previous * 100).round(1)
    return result


def product_report(loans, emis):
    """Return one row for each product: product, loans, lent, unpaid_pct. Worst product first."""
    lending = loans.groupby("product").agg(loans=("loan_id", "count"), lent=("principal", "sum")).reset_index()

    instalments = emis.merge(loans[["loan_id", "product"]], on="loan_id")
    instalments["unpaid"] = instalments["paid_on"].isna()
    unpaid = instalments.groupby("product")["unpaid"].mean().mul(100).round(1).reset_index(name="unpaid_pct")

    report = lending.merge(unpaid, on="product")
    return report.sort_values("unpaid_pct", ascending=False).reset_index(drop=True)
