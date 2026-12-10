import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load yearly performance data
df = pd.read_csv(
    DATA_DIR / "yearly_airline_performance.csv"
)

# Classify yearly financial performance
df["Financial_Performance"] = df["Total_Profit"].apply(
    lambda x: "Profitable" if x > 0
    else "Loss-Making" if x < 0
    else "Break-Even"
)

# Display yearly recovery pattern
print("\nYEARLY PROFIT RECOVERY ANALYSIS\n")

print(
    df[
        [
            "Year",
            "Total_Profit",
            "Profit_Margin_Percent",
            "Financial_Performance"
        ]
    ].to_string(
        index=False,
        formatters={
            "Total_Profit": "{:,.0f}".format,
            "Profit_Margin_Percent": "{:.2f}%".format
        }
    )
)

# Calculate year-over-year profit change

df["Profit_Change"] = df["Total_Profit"].diff()

# Identify years with the largest profit improvement

recovery_years = df.sort_values(
    by="Profit_Change",
    ascending=False
)

print("\nTOP 5 YEARS WITH LARGEST PROFIT IMPROVEMENT\n")

print(
    recovery_years[
        ["Year", "Total_Profit", "Profit_Change"]
    ].head(5).to_string(
        index=False,
        formatters={
            "Total_Profit": "{:,.0f}".format,
            "Profit_Change": "{:,.0f}".format
        }
    )
)

# Identify years with the largest profit decline

decline_years = df.sort_values(
    by="Profit_Change",
    ascending=True
)

print("\nTOP 5 YEARS WITH LARGEST PROFIT DECLINE\n")

print(
    decline_years[
        ["Year", "Total_Profit", "Profit_Change"]
    ].head(5).to_string(
        index=False,
        formatters={
            "Total_Profit": "{:,.0f}".format,
            "Profit_Change": "{:,.0f}".format
        }
    )
)

# Save complete yearly profit recovery analysis

df.to_csv(
    DATA_DIR / "airline_profit_recovery_analysis.csv",
    index=False
)

print("\nProfit recovery analysis saved successfully!")