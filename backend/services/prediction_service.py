import joblib
import pandas as pd
from pathlib import Path

# Locate the trained model
PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "ml_models" / "pm25_prediction_model.pkl"

# Load trained model
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
features = saved_data["features"]


def predict_pm25(previous_readings, city_code):
    """
    Predict current-day PM2.5 using previous-day pollutant readings.
    """

    input_data = {
        "City_Code": city_code,
        **previous_readings
    }

    input_df = pd.DataFrame([input_data])

    input_df = input_df[features]

    prediction = model.predict(input_df)[0]

    return round(float(prediction), 2)