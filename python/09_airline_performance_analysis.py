
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load analysis-ready data
df = pd.read_csv(DATA_DIR / "airline_analysis_ready.csv")

# Keep records with available financial data
financial_df = df[
    df["Financial_Analysis_Status"] == "Include"
].copy()

# Calculate airline-level performance
airline_performance = (
    financial_df
    .groupby("Airline")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Expenses=("Expenses", "sum"),
        Total_Profit=("Profit", "sum"),
        Financial_Years=("Year", "nunique"),
        Loss_Making_Years=("Profit", lambda x: (x < 0).sum()),
        Profitable_Years=("Profit", lambda x: (x > 0).sum())
    )
    .reset_index()
)

# Calculate overall profit margin
airline_performance["Overall_Profit_Margin"] = (
    airline_performance["Total_Profit"]
    / airline_performance["Total_Revenue"]
) * 100

# Calculate average annual profit
airline_performance["Average_Annual_Profit"] = (
    airline_performance["Total_Profit"]
    / airline_performance["Financial_Years"]
)

# Sort by total revenue
airline_performance = airline_performance.sort_values(
    "Total_Revenue",
    ascending=False
)

# Save results
output_path = DATA_DIR / "airline_performance_summary.csv"
airline_performance.to_csv(output_path, index=False)

# Display complete summary
print("IMPROVED AIRLINE PERFORMANCE SUMMARY")

print(
    airline_performance.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Total_Expenses": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format,
            "Overall_Profit_Margin": "{:.2f}%".format,
            "Average_Annual_Profit": "{:,.2f}".format
        }
    )
)

print("\nTOP 5 AIRLINES BY OVERALL PROFIT MARGIN")

print(
    airline_performance.nlargest(5, "Overall_Profit_Margin")[
        ["Airline", "Overall_Profit_Margin", "Financial_Years"]
    ].to_string(index=False)
)

print("\nSaved successfully:", output_path)
