
import pandas as pd
from pathlib import Path

# Locate project and raw data folder
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "raw"

files = [
    "airline_revenues.csv",
    "airline_expenses.csv",
    "airline_passengers.csv"
]

datasets = {}

# Load datasets
for file in files:
    df = pd.read_csv(data_folder / file)
    datasets[file] = df

# 1. Check duplicate years
for name, df in datasets.items():
    print("\nDATASET:", name)

    print("Duplicate years:", df["Year"].duplicated().sum())

    # 2. Check missing years
    expected_years = set(range(1995, 2019))
    actual_years = set(df["Year"])

    print("Missing years:", sorted(expected_years - actual_years))

    # 3. Check zero values
    print("Total zero values:", (df.drop(columns="Year") == 0).sum().sum())

# 4. Compare airline columns
revenue_columns = set(datasets["airline_revenues.csv"].columns)
expense_columns = set(datasets["airline_expenses.csv"].columns)
passenger_columns = set(datasets["airline_passengers.csv"].columns)

print("\nCOLUMN COMPARISON")

print("Revenue vs Expenses:",
      revenue_columns == expense_columns)

print("Revenue columns missing in Passengers:",
      sorted(revenue_columns - passenger_columns))

print("Passenger columns missing in Revenue:",
      sorted(passenger_columns - revenue_columns))
