
import pandas as pd
import numpy as np
import joblib
import os

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
file_path = "datasets/raw/sample_air_pollution.csv"

df = pd.read_csv(file_path)

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort records city-wise by date
df = df.sort_values(["City", "Date"])

# Create previous-day pollutant features
pollutants = ["PM2_5", "PM10", "CO", "NO2", "SO2", "O3"]

for column in pollutants:
    df[f"Previous_{column}"] = df.groupby("City")[column].shift(1)

# Target: current-day PM2.5
df = df.dropna().copy()

# Convert city names into numerical values
df["City_Code"] = df["City"].astype("category").cat.codes

# Select input features
features = [
    "City_Code",
    "Previous_PM2_5",
    "Previous_PM10",
    "Previous_CO",
    "Previous_NO2",
    "Previous_SO2",
    "Previous_O3"
]

X = df[features]
y = df["PM2_5"]

# Split data into training and testing sets
# Chronological train-test split
unique_dates = sorted(df["Date"].unique())

split_index = int(len(unique_dates) * 0.80)

training_dates = unique_dates[:split_index]
testing_dates = unique_dates[split_index:]

train_mask = df["Date"].isin(training_dates)
test_mask = df["Date"].isin(testing_dates)

X_train = X.loc[train_mask]
X_test = X.loc[test_mask]

y_train = y.loc[train_mask]
y_test = y.loc[test_mask]

# Create Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict PM2.5
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\n========== PM2.5 PREDICTION RESULTS ==========")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Mean Absolute Error:", round(mae, 2))
print("Root Mean Squared Error:", round(rmse, 2))
print("R2 Score:", round(r2, 2))

# Save trained model
os.makedirs("ml_models", exist_ok=True)

joblib.dump(
    {"model": model, "features": features},
    "ml_models/pm25_prediction_model.pkl"
)

print("\nMachine Learning model saved successfully!")
print("File: ml_models/pm25_prediction_model.pkl")
