
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
revenue = pd.read_csv(RAW_DIR / "airline_revenues.csv")
expenses = pd.read_csv(RAW_DIR / "airline_expenses.csv")
passengers = pd.read_csv(RAW_DIR / "airline_passengers.csv")


# Convert wide format into long format
def transform_data(df, value_name):

    df = df.copy()

    # Clean column-name whitespace
    df.columns = df.columns.str.strip()

    # Keep airline columns only
    airline_columns = [
        col for col in df.columns
        if col != "Year"
        and not col.startswith("--")
        and not col.lower().startswith("total")
    ]

    # Reshape data
    long_df = df.melt(
        id_vars=["Year"],
        value_vars=airline_columns,
        var_name="Airline",
        value_name=value_name
    )

    long_df["Airline"] = long_df["Airline"].str.strip()

    return long_df


# Transform each dataset
revenue_long = transform_data(revenue, "Revenue")
expenses_long = transform_data(expenses, "Expenses")
passengers_long = transform_data(passengers, "Passengers")


# Combine using Year and Airline
airline_data = revenue_long.merge(
    expenses_long,
    on=["Year", "Airline"],
    how="outer"
)

airline_data = airline_data.merge(
    passengers_long,
    on=["Year", "Airline"],
    how="outer"
)

# Sort records
airline_data = airline_data.sort_values(
    ["Year", "Airline"]
).reset_index(drop=True)

# Save transformed dataset
output_path = PROCESSED_DIR / "airline_data_long.csv"
airline_data.to_csv(output_path, index=False)

# Display results
print("Transformed dataset shape:", airline_data.shape)
print("\nFirst five rows:")
print(airline_data.head())

print("\nMissing values:")
print(airline_data.isnull().sum())

print("\nUnique airlines:", airline_data["Airline"].nunique())
print("Unique years:", airline_data["Year"].nunique())

print("\nSaved successfully to:", output_path)
