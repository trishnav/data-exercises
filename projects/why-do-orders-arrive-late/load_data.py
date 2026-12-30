"""Load the eight Olist CSV files from data/ into olist.db. Run it once: python load_data.py"""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DB = HERE / "olist.db"

# Every column is TEXT, except the ones we do arithmetic with.
WHOLE = {"order_item_id", "payment_sequential", "payment_installments", "review_score"}
DECIMAL = {"price", "freight_value", "payment_value"}


def column(name):
    kind = "INTEGER" if name in WHOLE else "REAL" if name in DECIMAL else "TEXT"
    return f"{name} {kind}"


DB.unlink(missing_ok=True)  # start fresh, so running it twice is safe
con = sqlite3.connect(DB)

for path in sorted(DATA.glob("*.csv")):
    table = path.stem  # orders.csv becomes the table orders
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader)
        con.execute(f"CREATE TABLE {table} ({', '.join(column(name) for name in header)})")
        marks = ", ".join("?" for name in header)
        # An empty cell in the CSV becomes NULL in the database.
        rows = ([value or None for value in row] for row in reader)
        con.executemany(f"INSERT INTO {table} VALUES ({marks})", rows)
    count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table:15} {count:>8,} rows")

# Indexes on the columns we join on, so the joins are fast.
for table in ["orders", "order_items", "payments", "reviews"]:
    con.execute(f"CREATE INDEX {table}_order_id ON {table} (order_id)")
con.execute("CREATE INDEX customers_customer_id ON customers (customer_id)")
con.execute("CREATE INDEX sellers_seller_id ON sellers (seller_id)")

con.commit()
con.close()
