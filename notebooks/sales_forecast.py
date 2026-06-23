import pandas as pd
from sklearn.linear_model import LinearRegression

# Monthly sales data
data = {
    "Month": [1, 2, 3, 4, 5],
    "Sales": [107000, 80000, 11000, 165000, 4000]
}

df = pd.DataFrame(data)

# Input (X) and Output (y)
X = df[["Month"]]
y = df["Sales"]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict Month 6 sales
prediction = model.predict(pd.DataFrame({"Month": [6]}))

print("Predicted Sales for Month 6:")
print(prediction[0])