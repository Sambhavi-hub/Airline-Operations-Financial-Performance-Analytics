
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

df = pd.read_csv(DATA_DIR / "airline_business_metrics.csv")

# Classify financial data availability
df["Financial_Data_Status"] = "Available"

df.loc[
    (df["Revenue"] == 0) & (df["Expenses"] == 0),
    "Financial_Data_Status"
] = "Zero Financial Values"

# Classify passenger data
df["Passenger_Data_Status"] = "Available"

df.loc[
    df["Passengers"] == 0,
    "Passenger_Data_Status"
] = "Zero Passengers"

# Identify records requiring review
df["Financial_Analysis_Status"] = "Include"

df.loc[
    (df["Revenue"] == 0) | (df["Expenses"] == 0),
    "Financial_Analysis_Status"
] = "Review"

# Save classified dataset
output_path = DATA_DIR / "airline_analysis_ready.csv"

df.to_csv(output_path, index=False)

# Display results
print("Financial Data Status:")
print(df["Financial_Data_Status"].value_counts())

print("\nPassenger Data Status:")
print(df["Passenger_Data_Status"].value_counts())

print("\nFinancial Analysis Status:")
print(df["Financial_Analysis_Status"].value_counts())

print("\nRecords with passengers but zero financial values:")

print(
    df[
        (df["Revenue"] == 0) &
        (df["Expenses"] == 0) &
        (df["Passengers"] > 0)
    ][["Year", "Airline", "Revenue", "Expenses", "Passengers"]]
)

print("\nSaved successfully:", output_path)
