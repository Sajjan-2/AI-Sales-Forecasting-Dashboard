import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore.csv")

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create Year-Month column
df["YearMonth"] = df["Order Date"].dt.to_period("M")

# Monthly sales
monthly_sales = df.groupby("YearMonth")["Sales"].sum()

print(monthly_sales.head())

# Plot
plt.figure(figsize=(12,6))
monthly_sales.plot()

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)
plt.tight_layout()
plt.show()