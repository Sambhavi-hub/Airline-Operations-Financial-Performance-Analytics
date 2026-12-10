import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load year-over-year analysis
df = pd.read_csv(
    DATA_DIR / "year_over_year_analysis.csv"
)

print("\nAVAILABLE COLUMNS\n")
print(df.columns.tolist())

# Top 5 years with highest expense growth

highest_expense_growth = df.sort_values(
    by="Total_Expenses_YoY_Percent",
    ascending=False
).head(5)

print("\nTOP 5 YEARS WITH HIGHEST EXPENSE GROWTH\n")

print(
    highest_expense_growth[
        ["Year", "Total_Expenses", "Total_Expenses_YoY_Percent"]
    ].to_string(
        index=False,
        formatters={
            "Total_Expenses": "${:,.0f}".format,
            "Total_Expenses_YoY_Percent": "{:.2f}%".format
        }
    )
)

# Filter years with actual expense declines
expense_declines = df[
    df["Total_Expenses_YoY_Percent"] < 0
]

# Sort by largest decline
highest_expense_decline = expense_declines.sort_values(
    by="Total_Expenses_YoY_Percent",
    ascending=True
).head(5)

print("\nTOP 5 YEARS WITH LARGEST EXPENSE DECLINE\n")

print(
    highest_expense_decline[
        ["Year", "Total_Expenses", "Total_Expenses_YoY_Percent"]
    ].to_string(
        index=False,
        formatters={
            "Total_Expenses": "${:,.0f}".format,
            "Total_Expenses_YoY_Percent": "{:.2f}%".format
        }
    )
)

# Calculate the difference between expense growth and revenue growth

df["Expense_Growth_Over_Revenue"] = (
    df["Total_Expenses_YoY_Percent"]
    - df["Total_Revenue_YoY_Percent"]
)

# Find years when expenses grew faster than revenue
expense_pressure = df[
    df["Expense_Growth_Over_Revenue"] > 0
].sort_values(
    by="Expense_Growth_Over_Revenue",
    ascending=False
)

print("\nTOP 5 YEARS WITH HIGHEST EXPENSE PRESSURE\n")

print(
    expense_pressure[
        [
            "Year",
            "Total_Revenue_YoY_Percent",
            "Total_Expenses_YoY_Percent",
            "Expense_Growth_Over_Revenue",
            "Profit_Margin_Change"
        ]
    ].head(5).to_string(
        index=False,
        formatters={
            "Total_Revenue_YoY_Percent": "{:.2f}%".format,
            "Total_Expenses_YoY_Percent": "{:.2f}%".format,
            "Expense_Growth_Over_Revenue": "{:.2f} percentage points".format,
            "Profit_Margin_Change": "{:.2f} pp".format
        }
    )
)

# Save expense pressure analysis

expense_pressure.to_csv(
    DATA_DIR / "airline_expense_pressure_analysis.csv",
    index=False
)

print("\nExpense pressure analysis saved successfully!")