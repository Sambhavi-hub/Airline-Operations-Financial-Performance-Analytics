
import pandas as pd
from pathlib import Path

# Locate the raw data folder
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "raw"

# List of datasets
files = [
    "airline_revenues.csv",
    "airline_expenses.csv",
    "airline_passengers.csv",
    "all_data.csv"
]

# Inspect each dataset
for file in files:
    print("\n" + "=" * 60)
    print("DATASET:", file)
    print("=" * 60)

    df = pd.read_csv(data_folder / file)

    print("\nShape (rows, columns):")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nYear range:")
    if "Year" in df.columns:
        print(df["Year"].min(), "to", df["Year"].max())
