
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Load transformed dataset
df = pd.read_csv(PROCESSED_DIR / "airline_data_long.csv")

# Calculate profit
df["Profit"] = df["Revenue"] - df["Expenses"]

# Calculate profit margin
df["Profit_Margin_Percent"] = (
    df["Profit"] / df["Revenue"].replace(0, pd.NA)
) * 100

# Calculate revenue per passenger
df["Revenue_Per_Passenger"] = (
    df["Revenue"] / df["Passengers"].replace(0, pd.NA)
)

# Calculate expenses per passenger
df["Expenses_Per_Passenger"] = (
    df["Expenses"] / df["Passengers"].replace(0, pd.NA)
)

# Sort data
df = df.sort_values(
    ["Year", "Airline"]
).reset_index(drop=True)

# Save new dataset
output_path = PROCESSED_DIR / "airline_business_metrics.csv"
df.to_csv(output_path, index=False)

# Display results
print("Dataset shape:", df.shape)

print("\nFirst five rows:")
print(df.head())

print("\nSummary statistics:")
print(df[[
    "Revenue",
    "Expenses",
    "Passengers",
    "Profit",
    "Profit_Margin_Percent"
]].describe())

print("\nNumber of profitable records:", (df["Profit"] > 0).sum())
print("Number of loss-making records:", (df["Profit"] < 0).sum())

print("\nSaved successfully to:", output_path)
