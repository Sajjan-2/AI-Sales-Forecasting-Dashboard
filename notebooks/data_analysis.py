import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("First 5 Rows:")
print(df.head())

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nAverage Sales:")
print(df["Sales"].mean())

print("\nSales by Region:")
print(df.groupby("Region")["Sales"].sum())

print("\nSales by Product:")
print(df.groupby("Product")["Sales"].sum())