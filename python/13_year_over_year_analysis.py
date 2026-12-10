
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

df = pd.read_csv(
    DATA_DIR / "yearly_airline_performance.csv"
)

# Sort chronologically
df = df.sort_values("Year").reset_index(drop=True)

# Calculate year-over-year percentage changes
metrics = [
    "Total_Revenue",
    "Total_Expenses",
    "Total_Profit",
    "Total_Passengers"
]

for column in metrics:
    df[column + "_YoY_Percent"] = (
        df[column].pct_change() * 100
    )

# Calculate change in profit margin in percentage points
df["Profit_Margin_Change"] = (
    df["Profit_Margin_Percent"].diff()
)

# Save the analysis
output_path = DATA_DIR / "year_over_year_analysis.csv"
df.to_csv(output_path, index=False)

# Display selected columns
print("\nYEAR-OVER-YEAR PERFORMANCE ANALYSIS\n")

columns = [
    "Year",
    "Total_Revenue_YoY_Percent",
    "Total_Expenses_YoY_Percent",
    "Total_Profit_YoY_Percent",
    "Total_Passengers_YoY_Percent",
    "Profit_Margin_Change"
]

print(df[columns].to_string(
    index=False,
    formatters={
        "Total_Revenue_YoY_Percent": "{:.2f}%".format,
        "Total_Expenses_YoY_Percent": "{:.2f}%".format,
        "Total_Profit_YoY_Percent": "{:.2f}%".format,
        "Total_Passengers_YoY_Percent": "{:.2f}%".format,
        "Profit_Margin_Change": "{:.2f}".format
    }
))

print("\nSaved successfully:", output_path)
