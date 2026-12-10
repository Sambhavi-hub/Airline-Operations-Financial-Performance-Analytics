import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load yearly performance data
df = pd.read_csv(
    DATA_DIR / "yearly_airline_performance.csv"
)

# Highest profit years
top_profit = df.nlargest(5, "Total_Profit")

print("\nTOP 5 YEARS BY TOTAL PROFIT\n")

print(
    top_profit[
        ["Year", "Total_Revenue", "Total_Expenses",
         "Total_Profit", "Profit_Margin_Percent"]
    ].to_string(index=False)
)

# Lowest profit years
lowest_profit = df.nsmallest(5, "Total_Profit")

print("\nBOTTOM 5 YEARS BY TOTAL PROFIT\n")

print(
    lowest_profit[
        ["Year", "Total_Revenue", "Total_Expenses",
         "Total_Profit", "Profit_Margin_Percent"]
    ].to_string(index=False)
)

# Top 5 years by profit margin

top_margin = df.nlargest(
    5, "Profit_Margin_Percent"
)

print("\nTOP 5 YEARS BY PROFIT MARGIN\n")

print(
    top_margin[
        ["Year", "Total_Revenue",
         "Total_Profit", "Profit_Margin_Percent"]
    ].to_string(index=False)
)


# Bottom 5 years by profit margin

bottom_margin = df.nsmallest(
    5, "Profit_Margin_Percent"
)

print("\nBOTTOM 5 YEARS BY PROFIT MARGIN\n")

print(
    bottom_margin[
        ["Year", "Total_Revenue",
         "Total_Profit", "Profit_Margin_Percent"]
    ].to_string(index=False)
)

# Combine rankings

top_profit["Analysis_Category"] = "Top Profit"
lowest_profit["Analysis_Category"] = "Lowest Profit"

top_margin["Analysis_Category"] = "Top Profit Margin"
bottom_margin["Analysis_Category"] = "Lowest Profit Margin"

unusual_years = pd.concat([
    top_profit,
    lowest_profit,
    top_margin,
    bottom_margin
])

# Remove duplicate year-category combinations
unusual_years = unusual_years.drop_duplicates(
    subset=["Year", "Analysis_Category"]
)

# Save results
unusual_years.to_csv(
    DATA_DIR / "airline_unusual_year_analysis.csv",
    index=False
)

print("\nUnusual Year Analysis Saved Successfully!")