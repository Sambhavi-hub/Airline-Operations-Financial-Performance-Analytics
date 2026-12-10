import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load airline business metrics
df = pd.read_csv(
    DATA_DIR / "airline_analysis_ready.csv"
)

# Keep only records with available financial data
financial_df = df[
    df["Financial_Analysis_Status"] == "Include"
].copy()

# Classify financial performance
financial_df["Performance_Status"] = financial_df["Profit"].apply(
    lambda x: "Profitable" if x > 0
    else "Loss-Making" if x < 0
    else "Break-Even"
)

# Group by airline
stability = financial_df.groupby("Airline").agg(
    Financial_Years=("Year", "count"),
    Profitable_Years=("Performance_Status",
                      lambda x: (x == "Profitable").sum()),
    Loss_Making_Years=("Performance_Status",
                       lambda x: (x == "Loss-Making").sum()),
    Break_Even_Years=("Performance_Status",
                      lambda x: (x == "Break-Even").sum()),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

# Calculate profitability percentage
stability["Profitability_Percentage"] = (
    stability["Profitable_Years"]
    / stability["Financial_Years"] * 100
)

# Calculate overall profit margin
stability["Overall_Profit_Margin"] = (
    stability["Total_Profit"]
    / stability["Total_Revenue"] * 100
)

# Rank by profitability percentage
stability = stability.sort_values(
    by="Profitability_Percentage",
    ascending=False
)

print("\nAIRLINE FINANCIAL STABILITY ANALYSIS\n")

print(
    stability.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.0f}".format,
            "Total_Profit": "{:,.0f}".format,
            "Profitability_Percentage": "{:.2f}%".format,
            "Overall_Profit_Margin": "{:.2f}%".format
        }
    )
)

# Save airline financial stability analysis

stability.to_csv(
    DATA_DIR / "airline_financial_stability.csv",
    index=False
)

print("\nAirline financial stability analysis saved successfully!")