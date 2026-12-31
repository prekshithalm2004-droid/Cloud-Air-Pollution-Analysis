
import unittest
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app import app


class AirPollutionAPITest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    # Test 1: Home API
    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    # Test 2: Health API
    def test_health(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)

    # Test 3: Dataset summary API
    def test_dataset_summary(self):
        response = self.client.get("/api/dataset-summary")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["total_records"], 90)
        self.assertEqual(len(data["cities"]), 3)

    # Test 4: City analysis API
    def test_city_analysis(self):
        response = self.client.get("/api/city-analysis")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(len(data["data"]), 3)

    # Test 5: PM2.5 prediction API
    def test_prediction(self):
        readings = {
            "city": "Bengaluru",
            "Previous_PM2_5": 60,
            "Previous_PM10": 100,
            "Previous_CO": 0.7,
            "Previous_NO2": 20,
            "Previous_SO2": 10,
            "Previous_O3": 45
        }

        response = self.client.post(
            "/api/predict-pm25",
            json=readings
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertIn("predicted_value", data)

    # Test 6: AQI category API
    def test_aqi_category(self):
        response = self.client.post(
            "/api/aqi-category",
            json={"pm25_sub_index": 58.75}
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["category"], "Satisfactory")

    # Test 7: Invalid prediction input
    def test_invalid_prediction(self):
        response = self.client.post(
            "/api/predict-pm25",
            json={"city": "Invalid City"}
        )

        self.assertEqual(response.status_code, 400)

    # Test 8: Reject NaN pollutant value
    def test_prediction_rejects_nan(self):
        readings = {
            "city": "Bengaluru",
            "Previous_PM2_5": "NaN",
            "Previous_PM10": 100,
            "Previous_CO": 0.7,
            "Previous_NO2": 20,
            "Previous_SO2": 10,
            "Previous_O3": 45
        }

        response = self.client.post(
            "/api/predict-pm25",
            json=readings
        )

        self.assertEqual(response.status_code, 400)

    # Test 9: Reject Infinity pollutant value
    def test_prediction_rejects_infinity(self):
        readings = {
            "city": "Bengaluru",
            "Previous_PM2_5": "Infinity",
            "Previous_PM10": 100,
            "Previous_CO": 0.7,
            "Previous_NO2": 20,
            "Previous_SO2": 10,
            "Previous_O3": 45
        }

        response = self.client.post(
            "/api/predict-pm25",
            json=readings
        )

        self.assertEqual(response.status_code, 400)

    # Test 10: Reject negative pollutant value
    def test_prediction_rejects_negative(self):
        readings = {
            "city": "Bengaluru",
            "Previous_PM2_5": -10,
            "Previous_PM10": 100,
            "Previous_CO": 0.7,
            "Previous_NO2": 20,
            "Previous_SO2": 10,
            "Previous_O3": 45
        }

        response = self.client.post(
            "/api/predict-pm25",
            json=readings
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
