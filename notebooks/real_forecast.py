import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("data/superstore.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Monthly sales
monthly_sales = (
    df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"]
    .sum()
    .reset_index()
)

# Create month index
monthly_sales["Month_Number"] = range(1, len(monthly_sales) + 1)

# Features and target
X = monthly_sales[["Month_Number"]]
y = monthly_sales["Sales"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict next month
next_month = len(monthly_sales) + 1

prediction = model.predict(
    pd.DataFrame({"Month_Number": [next_month]})
)

print("Forecasted Sales for Next Month:")
print(round(prediction[0], 2))