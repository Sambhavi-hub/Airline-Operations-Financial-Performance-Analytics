import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load matched-period airline analysis
df = pd.read_csv(
    DATA_DIR / "matched_period_airline_analysis.csv"
)

# Calculate expenses per passenger
df["Expenses_Per_Passenger"] = (
    df["Total_Expenses"] / df["Total_Passengers"]
)

# Rank airlines by expenses per passenger
top_expenses_per_passenger = df.sort_values(
    by="Expenses_Per_Passenger",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY EXPENSES PER PASSENGER\n")

print(
    top_expenses_per_passenger[
        ["Airline", "Expenses_Per_Passenger", "Matched_Years"]
    ].to_string(
        index=False,
        formatters={
            "Expenses_Per_Passenger": "${:.2f}".format
        }
    )
)

# Save expenses per passenger ranking

top_expenses_per_passenger.to_csv(
    DATA_DIR / "airline_expenses_per_passenger.csv",
    index=False
)

print("\nExpenses per passenger analysis saved successfully!")