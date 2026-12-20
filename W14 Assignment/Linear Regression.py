# Amarnath Pohanerkar
# Date - 12-07-2026
# House price predictor using linear regression.

# import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample dataset created.
data = {
    'Square_Feet': [
        1000, 1200, 1500, 1800, 2000,
        2200, 2500, 2700, 3000, 3200,
        1100, 1400, 1700, 1900, 2100,
        2300, 2600, 2800, 3100, 3500
    ],

    'Bedrooms': [
        2, 2, 3, 3, 3,
        4, 4, 4, 4, 5,
        2, 3, 3, 3, 4,
        4, 4, 5, 5, 5
    ],

    'Age': [
        10, 15, 5, 8, 12,
        3, 7, 10, 5, 2,
        20, 15, 10, 8, 6,
        4, 3, 2, 5, 1
    ],

    'Price': [
        180000, 200000, 260000, 290000, 310000,
        350000, 390000, 410000, 450000, 490000,
        175000, 235000, 270000, 300000, 330000,
        365000, 405000, 440000, 470000, 530000
    ]
}

df = pd.DataFrame(data)

print(df)

# Explore the dataset
print(df.head())

print(df.info())

print(df.describe())

print(df.isnull().sum())

# Define independent and dependent variables
X = df[['Square_Feet', 'Bedrooms', 'Age']]

y = df['Price']

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Multiple Linear Regression
model = LinearRegression()

model.fit(X_train, y_train)

# Display regression coefficients

print("Intercept:", model.intercept_)

print("Coefficients:")

for feature, coefficient in zip(X.columns, model.coef_):
    print(feature, ":", coefficient)

# Make predictions
y_pred = model.predict(X_test)

results = pd.DataFrame({
    'Actual Price': y_test,
    'Predicted Price': y_pred
})

print(results)

# Evaluate the model
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)


# Visualize actual vs predicted house prices
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred)
# Red perfect-prediction line (y = x)
min_val = min(y_test.min(), y_pred.min())
max_val = max(y_test.max(), y_pred.max())
plt.plot([min_val, max_val], [min_val, max_val], color="red", linestyle="--", label="Perfect Prediction")
plt.legend()
plt.xlabel("Actual House Prices")

plt.ylabel("Predicted House Prices")

plt.title("Actual vs Predicted House Prices")

plt.grid(True)

plt.show()

# Predict the price of a new house
new_house = pd.DataFrame({
    'Square_Feet': [2500],
    'Bedrooms': [4],
    'Age': [5]
})

predicted_price = model.predict(new_house)

print("Predicted House Price: $",
      round(predicted_price[0], 2))
