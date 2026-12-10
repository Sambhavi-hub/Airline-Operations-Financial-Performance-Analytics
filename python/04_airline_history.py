
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "raw"

df = pd.read_csv(data_folder / "airline_revenues.csv")

airlines = [
    "Continental",
    "Northwest",
    "US Airways",
    "America West",
    "jetBlue",
    "AirTran",
    "Virgin America",
    "Allegiant"
]

history = []

for airline in airlines:

    zero_years = df.loc[df[airline] == 0, "Year"].tolist()

    history.append({
    "Airline": airline,
    "First_Non_Zero_Revenue_Year": min(df.loc[df[airline] != 0, "Year"]),
    "Last_Non_Zero_Revenue_Year": max(df.loc[df[airline] != 0, "Year"]),
    "Zero_Years": zero_years
})

history_df = pd.DataFrame(history)

print(history_df.to_string(index=False))

# Save the reference for later investigation
history_df.to_csv(
    project_folder / "data" / "processed" / "airline_history_review.csv",
    index=False
)

print("\nAirline history review saved successfully!")
