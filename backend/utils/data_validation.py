
import pandas as pd
import os

REQUIRED_COLUMNS = [
    "Date",
    "City",
    "Station",
    "PM2_5",
    "PM10",
    "CO",
    "NO2",
    "SO2",
    "O3"
]


def validate_dataset(file_path):

    if not os.path.exists(file_path):
        return False, "Dataset file not found."

    try:
        df = pd.read_csv(file_path)

        # Check required columns
        missing_columns = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing_columns:
            return False, f"Missing columns: {missing_columns}"

        # Check empty values
        if df[REQUIRED_COLUMNS].isnull().any().any():
            return False, "Dataset contains missing values."

        # Check date format
        df["Date"] = pd.to_datetime(
            df["Date"], errors="coerce"
        )

        if df["Date"].isnull().any():
            return False, "Invalid date values found."

        # Check pollutant values are numeric
        pollutant_columns = REQUIRED_COLUMNS[3:]

        for column in pollutant_columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

        if df[pollutant_columns].isnull().any().any():
            return False, "Invalid pollutant values found."

        # Check negative pollutant values
        if (df[pollutant_columns] < 0).any().any():
            return False, "Negative pollutant values found."

        if df.empty:
            return False, "Dataset is empty."

        return True, {
            "message": "Dataset validation successful!",
            "total_records": len(df),
            "total_columns": len(df.columns),
            "cities": df["City"].unique().tolist()
        }

    except Exception as error:
        return False, f"Validation error: {str(error)}"
