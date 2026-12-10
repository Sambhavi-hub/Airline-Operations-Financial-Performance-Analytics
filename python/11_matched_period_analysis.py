
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load the master analysis-ready dataset
df = pd.read_csv(DATA_DIR / "airline_analysis_ready.csv")

# Keep only records with valid financial data
# and positive passenger counts
matched = df[
    (df["Financial_Analysis_Status"] == "Include") &
    (df["Passengers"] > 0)
].copy()

# Calculate matched-period profit
matched["Profit"] = matched["Revenue"] - matched["Expenses"]

# Summarize using the same airline-year records
summary = matched.groupby("Airline").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Expenses=("Expenses", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Passengers=("Passengers", "sum"),
    Matched_Years=("Year", "count")
).reset_index()

# Calculate comparable performance metrics
summary["Profit_Margin_Percent"] = (
    summary["Total_Profit"] / summary["Total_Revenue"] * 100
)

summary["Revenue_Per_Passenger"] = (
    summary["Total_Revenue"] / summary["Total_Passengers"]
)

summary["Profit_Per_Passenger"] = (
    summary["Total_Profit"] / summary["Total_Passengers"]
)

summary = summary.sort_values(
    "Total_Profit", ascending=False
)

# Save output
output_path = DATA_DIR / "matched_period_airline_analysis.csv"
summary.to_csv(output_path, index=False)

print("\nMATCHED-PERIOD AIRLINE PERFORMANCE\n")

print(summary.to_string(
    index=False,
    formatters={
        "Total_Revenue": "{:,.0f}".format,
        "Total_Expenses": "{:,.0f}".format,
        "Total_Profit": "{:,.0f}".format,
        "Total_Passengers": "{:,.0f}".format,
        "Profit_Margin_Percent": "{:.2f}%".format,
        "Revenue_Per_Passenger": "{:.2f}".format,
        "Profit_Per_Passenger": "{:.2f}".format
    }
))

print("\nSaved successfully:", output_path)
print("\nTotal matched records:", len(matched))
