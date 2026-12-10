
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load analysis-ready dataset
df = pd.read_csv(DATA_DIR / "airline_analysis_ready.csv")

# Keep records with passenger data
passenger_df = df[df["Passengers"] > 0].copy()

# Calculate airline-level passenger performance
passenger_summary = (
    passenger_df
    .groupby("Airline")
    .agg(
        Total_Passengers=("Passengers", "sum"),
        Passenger_Years=("Year", "nunique"),
        Average_Annual_Passengers=("Passengers", "mean")
    )
    .reset_index()
)

# Sort by total passengers
passenger_summary = passenger_summary.sort_values(
    "Total_Passengers",
    ascending=False
)

# Save results
output_path = DATA_DIR / "airline_passenger_summary.csv"
passenger_summary.to_csv(output_path, index=False)

# Display summary
print("AIRLINE PASSENGER PERFORMANCE")

print(
    passenger_summary.to_string(
        index=False,
        formatters={
            "Total_Passengers": "{:,.0f}".format,
            "Average_Annual_Passengers": "{:,.0f}".format
        }
    )
)

print("\nTOP 5 AIRLINES BY TOTAL PASSENGERS")

print(
    passenger_summary.head(5).to_string(index=False)
)

print("\nSaved successfully:", output_path)
