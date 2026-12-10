import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load yearly analysis
df = pd.read_csv(
    DATA_DIR / "year_over_year_analysis.csv"
)

# Compare passenger growth with revenue growth
df["Revenue_Growth_Over_Passengers"] = (
    df["Total_Revenue_YoY_Percent"]
    - df["Total_Passengers_YoY_Percent"]
)

# Display yearly comparison
print("\nPASSENGER GROWTH VS REVENUE GROWTH\n")

print(
    df[
        [
            "Year",
            "Total_Revenue_YoY_Percent",
            "Total_Passengers_YoY_Percent",
            "Revenue_Growth_Over_Passengers"
        ]
    ].to_string(
        index=False,
        formatters={
            "Total_Revenue_YoY_Percent": "{:.2f}%".format,
            "Total_Passengers_YoY_Percent": "{:.2f}%".format,
            "Revenue_Growth_Over_Passengers": "{:.2f} pp".format
        }
    )
)

# Top 5 years where revenue growth exceeded passenger growth

top_years = df.dropna(
    subset=["Revenue_Growth_Over_Passengers"]
).sort_values(
    by="Revenue_Growth_Over_Passengers",
    ascending=False
)

print("\nTOP 5 YEARS: REVENUE GREW FASTER THAN PASSENGERS\n")

print(
    top_years[
        [
            "Year",
            "Total_Revenue_YoY_Percent",
            "Total_Passengers_YoY_Percent",
            "Revenue_Growth_Over_Passengers"
        ]
    ].head(5).to_string(index=False)
)


# Bottom 5 years where passenger growth exceeded revenue growth

bottom_years = df.dropna(
    subset=["Revenue_Growth_Over_Passengers"]
).sort_values(
    by="Revenue_Growth_Over_Passengers",
    ascending=True
)

print("\nTOP 5 YEARS: PASSENGER GROWTH EXCEEDED REVENUE GROWTH\n")

print(
    bottom_years[
        [
            "Year",
            "Total_Revenue_YoY_Percent",
            "Total_Passengers_YoY_Percent",
            "Revenue_Growth_Over_Passengers"
        ]
    ].head(5).to_string(index=False)
)

# Combine top and bottom rankings

top_years["Growth_Category"] = "Revenue Growth Higher"
bottom_years["Growth_Category"] = "Passenger Growth Higher"

growth_comparison = pd.concat(
    [top_years.head(5), bottom_years.head(5)]
)

# Save results
growth_comparison.to_csv(
    DATA_DIR / "passenger_revenue_growth_comparison.csv",
    index=False
)

print("\nPassenger vs Revenue Growth Analysis Saved Successfully!")