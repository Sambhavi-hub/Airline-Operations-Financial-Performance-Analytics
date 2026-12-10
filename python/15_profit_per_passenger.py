import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load matched-period airline analysis
df = pd.read_csv(
    DATA_DIR / "matched_period_airline_analysis.csv"
)

# Rank airlines by profit per passenger
top_profit_per_passenger = df.sort_values(
    by="Profit_Per_Passenger",
    ascending=False
).head(5)

print("\nTOP 5 AIRLINES BY PROFIT PER PASSENGER\n")

print(
    top_profit_per_passenger[
        ["Airline", "Profit_Per_Passenger", "Matched_Years"]
    ].to_string(
        index=False,
        formatters={
            "Profit_Per_Passenger": "${:.2f}".format
        }
    )
)

# Save top 5 profit per passenger ranking

top_profit_per_passenger.to_csv(
    DATA_DIR / "airline_profit_per_passenger.csv",
    index=False
)

print("\nProfit per passenger analysis saved successfully!")