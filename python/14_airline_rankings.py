
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load airline performance summary
df = pd.read_csv(
    DATA_DIR / "airline_performance_summary.csv"
)

# Rank airlines by total revenue
top_revenue = df.sort_values(
    by="Total_Revenue",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY TOTAL REVENUE\n")

print(
    top_revenue[
        ["Airline", "Total_Revenue", "Financial_Years"]
    ].to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.0f}".format
        }
    )
)

# Rank airlines by total profit
top_profit = df.sort_values(
    by="Total_Profit",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY TOTAL PROFIT\n")

print(
    top_profit[
        ["Airline", "Total_Profit", "Financial_Years"]
    ].to_string(
        index=False,
        formatters={
            "Total_Profit": "{:,.0f}".format
        }
    )
)

# Rank airlines by overall profit margin
top_margin = df.sort_values(
    by="Overall_Profit_Margin",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY OVERALL PROFIT MARGIN\n")

print(
    top_margin[
        ["Airline", "Overall_Profit_Margin", "Financial_Years"]
    ].to_string(
        index=False,
        formatters={
            "Overall_Profit_Margin": "{:.2f}%".format
        }
    )
)

# Combine all three rankings into one Excel-friendly CSV

rankings = pd.concat(
    [
        top_revenue.assign(Ranking_Category="Total Revenue"),
        top_profit.assign(Ranking_Category="Total Profit"),
        top_margin.assign(Ranking_Category="Profit Margin")
    ],
    ignore_index=True
)

# Save output
OUTPUT_DIR = BASE_DIR / "data" / "processed"

rankings.to_csv(
    OUTPUT_DIR / "airline_top_5_rankings.csv",
    index=False
)

print("\nRankings saved successfully!")

# Compare profitable and loss-making years

print("\nAIRLINE PROFITABILITY RECORD\n")

profitability = df[
    [
        "Airline",
        "Profitable_Years",
        "Loss_Making_Years",
        "Financial_Years"
    ]
].sort_values(
    by="Profitable_Years",
    ascending=False
)

print(profitability.to_string(index=False))

# Calculate percentage of profitable years

profitability["Profitability_Percentage"] = (
    profitability["Profitable_Years"]
    / profitability["Financial_Years"]
) * 100

profitability = profitability.sort_values(
    by="Profitability_Percentage",
    ascending=False
)

print("\nAIRLINE PROFITABILITY PERCENTAGE\n")

print(
    profitability[
        [
            "Airline",
            "Profitable_Years",
            "Financial_Years",
            "Profitability_Percentage"
        ]
    ].to_string(
        index=False,
        formatters={
            "Profitability_Percentage": "{:.2f}%".format
        }
    )
)

# Save airline profitability analysis

profitability.to_csv(
    OUTPUT_DIR / "airline_profitability_summary.csv",
    index=False
)

print("\nProfitability analysis saved successfully!")


# Rank airlines by average annual profit

top_average_profit = df.sort_values(
    by="Average_Annual_Profit",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY AVERAGE ANNUAL PROFIT\n")

print(
    top_average_profit[
        ["Airline", "Average_Annual_Profit", "Financial_Years"]
    ].to_string(
        index=False,
        formatters={
            "Average_Annual_Profit": "{:,.0f}".format
        }
    )
)

# Save average annual profit ranking

top_average_profit.to_csv(
    OUTPUT_DIR / "airline_average_annual_profit.csv",
    index=False
)

print("\nAverage annual profit analysis saved successfully!")

# Rank airlines by total expenses

top_expenses = df.sort_values(
    by="Total_Expenses",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY TOTAL EXPENSES\n")

print(
    top_expenses[
        ["Airline", "Total_Expenses", "Financial_Years"]
    ].to_string(
        index=False,
        formatters={
            "Total_Expenses": "${:,.0f}".format
        }
    )
)