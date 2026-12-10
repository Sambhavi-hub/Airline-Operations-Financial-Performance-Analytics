
import pandas as pd
from pathlib import Path

# Locate raw data
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "raw"

files = [
    "airline_revenues.csv",
    "airline_expenses.csv",
    "airline_passengers.csv"
]

for file in files:

    df = pd.read_csv(data_folder / file)

    print("\n" + "=" * 60)
    print("DATASET:", file)
    print("=" * 60)

    # Find columns containing zero values
    zero_counts = (df.drop(columns="Year") == 0).sum()

    print("\nColumns containing zero values:")
    print(zero_counts[zero_counts > 0])

    # Display years where each column has zero
    print("\nYears containing zero values:")

    for column in df.columns:
        if column != "Year":

            zero_years = df.loc[df[column] == 0, "Year"].tolist()

            if zero_years:
                print(column, ":", zero_years)
