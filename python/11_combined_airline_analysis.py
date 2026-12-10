
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load financial and passenger summaries
financial = pd.read_csv(
    DATA_DIR / "airline_performance_summary.csv"
)

passengers = pd.read_csv(
    DATA_DIR / "airline_passenger_summary.csv"
)

# Combine both summaries
combined = financial.merge(
    passengers,
    on="Airline",
    how="inner"
)

# Calculate revenue per passenger
combined["Revenue_Per_Passenger"] = (
    combined["Total_Revenue"] /
    combined["Total_Passengers"]
)

# Calculate profit per passenger
combined["Profit_Per_Passenger"] = (
    combined["Total_Profit"] /
    combined["Total_Passengers"]
)

# Sort by total profit
combined = combined.sort_values(
    "Total_Profit",
    ascending=False
)

# Save combined analysis
output_path = DATA_DIR / "combined_airline_analysis.csv"
combined.to_csv(output_path, index=False)

# Display selected columns
print("COMBINED AIRLINE PERFORMANCE")

print(
    combined[
        [
            "Airline",
            "Total_Revenue",
            "Total_Profit",
            "Overall_Profit_Margin",
            "Total_Passengers",
            "Revenue_Per_Passenger",
            "Profit_Per_Passenger"
        ]
    ].to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.0f}".format,
            "Total_Profit": "{:,.0f}".format,
            "Overall_Profit_Margin": "{:.2f}%".format,
            "Total_Passengers": "{:,.0f}".format,
            "Revenue_Per_Passenger": "{:.2f}".format,
            "Profit_Per_Passenger": "{:.2f}".format
        }
    )
)

print("\nSaved successfully:", output_path)

