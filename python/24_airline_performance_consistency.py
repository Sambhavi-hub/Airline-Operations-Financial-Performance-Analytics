
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load airline analysis-ready data
df = pd.read_csv(
    DATA_DIR / "airline_analysis_ready.csv"
)

# Display the data
print("\nAIRLINE ANALYSIS-READY DATA")
print(df.head())

print("\nAVAILABLE COLUMNS")
print(df.columns.tolist())


# Filter records with available financial data

financial_df = df[
    df["Financial_Analysis_Status"] == "Include"
].copy()

# Sort records by airline and year
financial_df = financial_df.sort_values(
    ["Airline", "Year"]
)

# Check filtered data
print("\nFINANCIAL RECORDS USED FOR CONSISTENCY ANALYSIS")

print("Total records:", len(financial_df))

print(
    "Number of airlines:",
    financial_df["Airline"].nunique()
)

print("\nFINANCIAL YEARS AVAILABLE PER AIRLINE")

print(
    financial_df.groupby("Airline")["Year"]
    .count()
    .to_string()
)


# Calculate airline performance consistency

consistency = financial_df.groupby("Airline").agg(
    Financial_Years=("Year", "count"),
    Average_Annual_Profit=("Profit", "mean"),
    Profit_Std_Dev=("Profit", "std"),
    Best_Annual_Profit=("Profit", "max"),
    Worst_Annual_Profit=("Profit", "min"),
    Average_Profit_Margin=("Profit_Margin_Percent", "mean"),
    Profit_Margin_Std_Dev=("Profit_Margin_Percent", "std")
).reset_index()

# Identify the best and worst financial years

best_years = financial_df.loc[
    financial_df.groupby("Airline")["Profit"].idxmax(),
    ["Airline", "Year"]
].rename(columns={"Year": "Best_Profit_Year"})

worst_years = financial_df.loc[
    financial_df.groupby("Airline")["Profit"].idxmin(),
    ["Airline", "Year"]
].rename(columns={"Year": "Worst_Profit_Year"})

# Merge year information
consistency = consistency.merge(
    best_years,
    on="Airline"
)

consistency = consistency.merge(
    worst_years,
    on="Airline"
)

# Sort by profit standard deviation
consistency = consistency.sort_values(
    "Profit_Std_Dev"
)

# Display results
print("\nAIRLINE PERFORMANCE CONSISTENCY ANALYSIS")

print(
    consistency.to_string(
        index=False,
        formatters={
            "Average_Annual_Profit": "{:,.0f}".format,
            "Profit_Std_Dev": "{:,.0f}".format,
            "Best_Annual_Profit": "{:,.0f}".format,
            "Worst_Annual_Profit": "{:,.0f}".format,
            "Average_Profit_Margin": "{:.2f}%".format,
            "Profit_Margin_Std_Dev": "{:.2f}".format
        }
    )
)


# Save airline performance consistency analysis

consistency.to_csv(
    DATA_DIR / "airline_performance_consistency.csv",
    index=False
)

print("\nAirline performance consistency analysis saved successfully!")
