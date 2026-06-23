import pandas as pd

# Load dataset
df = pd.read_csv("data/superstore.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create monthly sales series
monthly_sales = (
    df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"]
    .sum()
    .reset_index()
)

print(monthly_sales.head())
print("\nNumber of months:", len(monthly_sales))