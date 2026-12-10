
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load yearly airline performance data
df = pd.read_csv(
    DATA_DIR / "yearly_airline_performance.csv"
)

# Display the data
print("\nYEARLY AIRLINE PERFORMANCE DATA")
print(df.head())

print("\nAVAILABLE COLUMNS")
print(df.columns.tolist())


# Define historical periods

period_bins = [1994, 2000, 2005, 2010, 2014, 2018]

period_labels = [
    "1995-2000",
    "2001-2005",
    "2006-2010",
    "2011-2014",
    "2015-2018"
]

# Assign each year to its historical period
df["Historical_Period"] = pd.cut(
    df["Year"],
    bins=period_bins,
    labels=period_labels
)

# Check year-wise period classification
print("\nHISTORICAL PERIOD CLASSIFICATION")

print(
    df[["Year", "Historical_Period"]].to_string(index=False)
)


# Calculate historical period performance

period_analysis = df.groupby(
    "Historical_Period",
    observed=True
).agg(
    Total_Revenue=("Total_Revenue", "sum"),
    Total_Expenses=("Total_Expenses", "sum"),
    Total_Profit=("Total_Profit", "sum"),
    Total_Passengers=("Total_Passengers", "sum"),
    Average_Annual_Profit=("Total_Profit", "mean"),
    Average_Profit_Margin=("Profit_Margin_Percent", "mean"),
    Average_Airline_Count=("Airline_Count", "mean"),
    Years_Analyzed=("Year", "count")
).reset_index()

# Display results
print("\nHISTORICAL PERIOD PERFORMANCE ANALYSIS")

print(
    period_analysis.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.0f}".format,
            "Total_Expenses": "{:,.0f}".format,
            "Total_Profit": "{:,.0f}".format,
            "Total_Passengers": "{:,.0f}".format,
            "Average_Annual_Profit": "{:,.0f}".format,
            "Average_Profit_Margin": "{:.2f}%".format,
            "Average_Airline_Count": "{:.2f}".format
        }
    )
)


# Calculate additional comparison metrics

period_analysis["Average_Annual_Revenue"] = (
    period_analysis["Total_Revenue"] /
    period_analysis["Years_Analyzed"]
)

period_analysis["Average_Annual_Expenses"] = (
    period_analysis["Total_Expenses"] /
    period_analysis["Years_Analyzed"]
)

period_analysis["Average_Annual_Passengers"] = (
    period_analysis["Total_Passengers"] /
    period_analysis["Years_Analyzed"]
)

# Calculate overall period profit margin
period_analysis["Overall_Profit_Margin"] = (
    period_analysis["Total_Profit"] /
    period_analysis["Total_Revenue"] * 100
)

# Display additional metrics
print("\nCOMPARABLE HISTORICAL PERIOD METRICS")

print(
    period_analysis[
        [
            "Historical_Period",
            "Average_Annual_Revenue",
            "Average_Annual_Expenses",
            "Average_Annual_Profit",
            "Average_Annual_Passengers",
            "Average_Profit_Margin",
            "Overall_Profit_Margin"
        ]
    ].to_string(
        index=False,
        formatters={
            "Average_Annual_Revenue": "{:,.0f}".format,
            "Average_Annual_Expenses": "{:,.0f}".format,
            "Average_Annual_Profit": "{:,.0f}".format,
            "Average_Annual_Passengers": "{:,.0f}".format,
            "Average_Profit_Margin": "{:.2f}%".format,
            "Overall_Profit_Margin": "{:.2f}%".format
        }
    )
)


# Save historical period analysis

period_analysis.to_csv(
    DATA_DIR / "airline_historical_period_analysis.csv",
    index=False
)

print("\nHistorical period analysis saved successfully!")
