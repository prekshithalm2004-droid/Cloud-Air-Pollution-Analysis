
import math
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

from backend.services.prediction_service import predict_pm25
from backend.services.aqi_service import calculate_aqi

from backend.security_config import (
    DEBUG_MODE,
    SECRET_KEY,
    MAX_CONTENT_LENGTH
)


# --------------------------------------------------
# Flask Application Configuration
# --------------------------------------------------

app = Flask(__name__)

app.config["DEBUG"] = DEBUG_MODE
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

if SECRET_KEY:
    app.config["SECRET_KEY"] = SECRET_KEY


# Allow requests only from the local frontend
CORS(
    app,
    resources={
        r"/api/*": {
            "origins": [
                "http://127.0.0.1:5500",
                "http://localhost:5500"
            ]
        }
    }
)


# --------------------------------------------------
# Project Paths and Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "sample_air_pollution.csv"
)

CITY_CODES = {
    "Bengaluru": 0,
    "Davanagere": 1,
    "Mysuru": 2
}


# --------------------------------------------------
# Home API
# --------------------------------------------------

@app.route("/")
def home():

    return jsonify({
        "project": "Large-Scale Air Pollution Analysis and Environmental Risk Prediction",
        "status": "Backend Running Successfully"
    })


# --------------------------------------------------
# Health Check API
# --------------------------------------------------

@app.route("/api/health")
def health():

    return jsonify({
        "status": "healthy"
    })


# --------------------------------------------------
# Dataset Summary API
# --------------------------------------------------

@app.route("/api/dataset-summary")
def dataset_summary():

    if not DATASET_PATH.exists():
        return jsonify({
            "error": "Dataset file not found"
        }), 404

    try:
        df = pd.read_csv(DATASET_PATH)

        return jsonify({
            "dataset_type": "Simulated sample data",
            "total_records": int(len(df)),
            "cities": sorted(df["City"].unique().tolist()),
            "pollutants": [
                "PM2.5",
                "PM10",
                "CO",
                "NO2",
                "SO2",
                "O3"
            ]
        })

    except Exception:
        app.logger.exception("Dataset summary failed")

        return jsonify({
            "error": "Unable to read dataset"
        }), 500


# --------------------------------------------------
# PM2.5 Prediction API
# --------------------------------------------------

@app.route("/api/predict-pm25", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide valid JSON input"
        }), 400

    city = data.get("city")

    if not isinstance(city, str) or city not in CITY_CODES:
        return jsonify({
            "error": "Please provide a valid city"
        }), 400

    required_readings = [
        "Previous_PM2_5",
        "Previous_PM10",
        "Previous_CO",
        "Previous_NO2",
        "Previous_SO2",
        "Previous_O3"
    ]

    readings = {}

    try:

        for field in required_readings:

            value = float(data[field])

            if not math.isfinite(value) or value < 0:
                raise ValueError

            readings[field] = value

    except (KeyError, TypeError, ValueError, OverflowError):

        return jsonify({
            "error": "Provide all six previous-day pollutant readings as finite, non-negative numbers"
        }), 400

    try:

        prediction = predict_pm25(
            readings,
            CITY_CODES[city]
        )

        return jsonify({
            "city": city,
            "predicted_pollutant": "PM2.5",
            "predicted_value": float(prediction),
            "unit": "µg/m³",
            "dataset_type": "Model trained using simulated sample data"
        })

    except Exception:

        app.logger.exception("PM2.5 prediction failed")

        return jsonify({
            "error": "Prediction could not be completed"
        }), 500


# --------------------------------------------------
# AQI Category API
# --------------------------------------------------

@app.route("/api/aqi-category", methods=["POST"])
def aqi_category():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide valid JSON input"
        }), 400

    try:

        value = float(data["pm25_sub_index"])

        if not math.isfinite(value) or value < 0:
            raise ValueError

    except (KeyError, TypeError, ValueError, OverflowError):

        return jsonify({
            "error": "Provide a valid finite, non-negative PM2.5 sub-index"
        }), 400

    return jsonify({
        **calculate_aqi(value),
        "note": "Simplified PM2.5 category demonstration, not a complete CPCB AQI calculation."
    })


# --------------------------------------------------
# City-Wise Pollution Analysis API
# --------------------------------------------------

@app.route("/api/city-analysis")
def city_analysis():

    file_path = (
        PROJECT_ROOT
        / "datasets"
        / "processed"
        / "city_pollution_analysis.csv"
    )

    if not file_path.exists():
        return jsonify({
            "error": "Processed city analysis file not found"
        }), 404

    try:

        df = pd.read_csv(file_path)

        return jsonify({
            "data": df.to_dict(orient="records")
        })

    except Exception:

        app.logger.exception("City analysis failed")

        return jsonify({
            "error": "Unable to load city analysis data"
        }), 500


# --------------------------------------------------
# Run Flask Application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )
