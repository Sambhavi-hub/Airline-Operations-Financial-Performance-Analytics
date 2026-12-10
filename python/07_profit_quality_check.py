
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

df = pd.read_csv(DATA_DIR / "airline_business_metrics.csv")

# Count different profit categories
print("PROFIT CATEGORY COUNTS")

print("\nZero revenue records:")
print((df["Revenue"] == 0).sum())

print("\nZero expense records:")
print((df["Expenses"] == 0).sum())

print("\nZero passenger records:")
print((df["Passengers"] == 0).sum())

print("\nZero profit records:")
print((df["Profit"] == 0).sum())

# Display records where revenue is zero
print("\nRECORDS WITH ZERO REVENUE")

zero_revenue = df[df["Revenue"] == 0]

print(
    zero_revenue[
        ["Year", "Airline", "Revenue", "Expenses", "Passengers"]
    ].to_string(index=False)
)

# Display records with losses
print("\nLOSS-MAKING RECORDS")

loss_records = df[df["Profit"] < 0]

print(
    loss_records[
        ["Year", "Airline", "Revenue", "Expenses", "Profit"]
    ].head(15).to_string(index=False)
)

print("\nTotal loss-making records:", len(loss_records))

