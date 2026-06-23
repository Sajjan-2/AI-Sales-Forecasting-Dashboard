import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore.csv")

# Top 10 products by sales
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# Plot
plt.figure(figsize=(12,6))
top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.show()