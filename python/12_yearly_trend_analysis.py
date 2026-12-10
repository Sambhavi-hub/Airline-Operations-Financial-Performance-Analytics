
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

df = pd.read_csv(DATA_DIR / "airline_analysis_ready.csv")

# Use records with available financial data
# and positive passenger counts
matched = df[
    (df["Financial_Analysis_Status"] == "Include") &
    (df["Passengers"] > 0)
].copy()

matched["Profit"] = matched["Revenue"] - matched["Expenses"]

# Aggregate airline performance by year
yearly = matched.groupby("Year").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Expenses=("Expenses", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Passengers=("Passengers", "sum"),
    Airline_Count=("Airline", "nunique")
).reset_index()

# Calculate yearly profit margin
yearly["Profit_Margin_Percent"] = (
    yearly["Total_Profit"] / yearly["Total_Revenue"] * 100
)

# Save the result
output_path = DATA_DIR / "yearly_airline_performance.csv"
yearly.to_csv(output_path, index=False)

print("\nYEARLY AIRLINE PERFORMANCE\n")

print(yearly.to_string(
    index=False,
    formatters={
        "Total_Revenue": "{:,.0f}".format,
        "Total_Expenses": "{:,.0f}".format,
        "Total_Profit": "{:,.0f}".format,
        "Total_Passengers": "{:,.0f}".format,
        "Profit_Margin_Percent": "{:.2f}%".format
    }
))

print("\nSaved successfully:", output_path)
print("\nTotal years analyzed:", len(yearly))
