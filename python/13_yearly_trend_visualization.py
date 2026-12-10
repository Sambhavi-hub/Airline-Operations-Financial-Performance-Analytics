
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "reports"

# Create reports folder if it doesn't exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    DATA_DIR / "yearly_airline_performance.csv"
)

# Convert financial values into billions
df["Revenue_Billion"] = df["Total_Revenue"] / 1_000_000_000
df["Expenses_Billion"] = df["Total_Expenses"] / 1_000_000_000
df["Profit_Billion"] = df["Total_Profit"] / 1_000_000_000

# Chart 1: Revenue, Expenses and Profit
plt.figure(figsize=(12, 6))

plt.plot(df["Year"], df["Revenue_Billion"], label="Revenue")
plt.plot(df["Year"], df["Expenses_Billion"], label="Expenses")

plt.title("Financial Performance of Included Airlines (1995–2018)")
plt.xlabel("Year")
plt.ylabel("Amount (Billion USD)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_revenue_vs_expenses.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# Chart 2: Separate Profit Trend

plt.figure(figsize=(12, 6))

plt.plot(
    df["Year"],
    df["Profit_Billion"],
    marker="o",
    label="Total Profit"
)

# Reference line showing zero profit
plt.axhline(y=0, linestyle="--", label="Break-even Point")

plt.title("Annual Aggregate Profit of Included Airlines (1995–2018)")
plt.xlabel("Year")
plt.ylabel("Profit (Billion USD)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "02_profit_trend.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# Chart 3: Passenger trend
plt.figure(figsize=(12, 6))

plt.plot(
    df["Year"],
    df["Total_Passengers"] / 1_000_000,
    marker="o"
)

plt.title("Annual Passenger Volume for Airlines with Available Financial Data (1995–2018)")
plt.xlabel("Year")
plt.ylabel("Passengers (Millions)")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "03_yearly_passenger_trend.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Chart 4: Profit margin trend
plt.figure(figsize=(12, 6))

plt.plot(
    df["Year"],
    df["Profit_Margin_Percent"],
    marker="o"
)

plt.axhline(y=0, linestyle="--")

plt.title("Annual Aggregate Airline Profit Margin (1995–2018)")
plt.xlabel("Year")
plt.ylabel("Profit Margin (%)")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "04_yearly_profit_margin_trend.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

print("All three charts saved successfully in the reports folder.")

