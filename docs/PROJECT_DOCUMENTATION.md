# PROJECT DOCUMENTATION

## Project Title
**Large-Scale Air Pollution Analysis and Environmental Risk Prediction Using Distributed Computing**

## 1. Introduction
This project aims to develop an air pollution analysis platform that processes environmental data and predicts PM2.5 pollutant concentration. It uses Python, Flask, Apache Spark and Machine Learning techniques to analyse pollution data.

## 2. Project Objectives
- Collect and validate air pollution datasets.
- Analyse pollutant concentrations across different cities.
- Use Apache Spark for distributed data processing.
- Predict PM2.5 concentration using a Random Forest Regression model.
- Display pollution statistics through a web dashboard.
- Demonstrate air quality category classification.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Backend API development |
| HTML, CSS, JavaScript | Frontend development |
| Apache Spark (PySpark) | Distributed data processing |
| Pandas and NumPy | Data handling |
| Scikit-learn | Machine Learning |
| Random Forest Regression | PM2.5 prediction |
| Chart.js | Data visualisation |
| CSV | Dataset storage |
| SQLite | Planned application metadata storage |

## 4. Project Modules

### 4.1 Dataset Validation
Validates the dataset by checking required columns, missing values, date formats and invalid pollutant values.

### 4.2 Distributed Data Processing
Uses Apache Spark in local mode to load and process the pollution dataset and calculate city-wise pollutant averages.

### 4.3 PM2.5 Prediction
Uses a Random Forest Regression model to estimate PM2.5 concentration from previous-day pollutant readings and city information.

### 4.4 AQI Category Demonstration
Demonstrates air quality category classification using a supplied PM2.5 sub-index value. This is a simplified demonstration, not a complete CPCB AQI calculation.

### 4.5 Web Dashboard
Displays dataset information, pollution statistics, a city-wise pollution chart, PM2.5 predictions and the AQI category demonstration.

## 5. Dataset Details
The current development dataset is a simulated sample dataset containing 90 records from three cities:

- Bengaluru
- Mysuru
- Davanagere

The dataset contains the following pollutants:

- PM2.5
- PM10
- CO
- NO2
- SO2
- O3

**Note:** The current sample dataset is simulated test data, not official CPCB monitoring data.

## 6. API Endpoints

| Method | API Endpoint | Purpose |
|---|---|---|
| GET | / | Displays backend status |
| GET | /api/health | Checks backend health |
| GET | /api/dataset-summary | Returns dataset summary |
| GET | /api/city-analysis | Returns city-wise pollution analysis |
| POST | /api/predict-pm25 | Predicts PM2.5 concentration |
| POST | /api/aqi-category | Demonstrates AQI category classification |

## 7. Project Structure

```text
Cloud-Air-Pollution-Analysis/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   │   ├── prediction_service.py
│   │   └── aqi_service.py
│   └── utils/
│       └── data_validation.py
│
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── datasets/
│   ├── raw/
│   │   └── sample_air_pollution.csv
│   └── processed/
│       └── city_pollution_analysis.csv
│
├── ml_models/
│   ├── pollution_prediction.py
│   └── pm25_prediction_model.pkl
│
├── spark_jobs/
│   └── spark_processing.py
│
├── tests/
│   ├── test_validation.py
│   └── test_api.py
│
├── database/
├── cloud_storage/
├── reports/
├── docs/
│   └── PROJECT_DOCUMENTATION.md
│
├── README.md
└── requirements.txt
```

## 8. Testing and Validation
The project includes dataset validation and automated API tests.

The following seven API tests were successfully executed:

1. Home endpoint test.
2. Backend health test.
3. Dataset summary test.
4. City analysis test.
5. PM2.5 prediction test.
6. AQI category test.
7. Invalid prediction input test.

**Test Result:** 7 tests passed successfully.

## 9. Cloud Configuration Status
Apache Spark has been tested in local execution mode. The current prototype runs locally using Flask and a browser-based frontend.

Integration with an actual cloud platform and cloud storage is planned for a later development stage. Actual cloud deployment has not yet been completed.

## 10. Security and Data Protection
Security improvements planned for the next development stage include:

- Input validation for API requests.
- Secure handling of configuration values.
- Authentication and role-based access.
- HTTPS for deployed services.
- Secure cloud storage access permissions.

These features must be implemented and tested before they are described as completed security controls.

## 11. Current Limitations
- The current dataset contains simulated sample records.
- Spark has been tested in local mode, not on a cloud cluster.
- The prediction model currently estimates PM2.5 using previous-day readings.
- The AQI module is a simplified category demonstration.
- Actual cloud deployment and cloud storage integration are pending.

## 12. Future Enhancements
- Integrate official air pollution datasets.
- Deploy the application on a public cloud platform.
- Integrate cloud storage.
- Improve prediction using larger historical datasets.
- Implement complete CPCB AQI calculation with the required pollutant measurements.
- Add secure user authentication and role-based access.
- Improve dashboard visualisation and reporting.

## 13. Conclusion
The project prototype demonstrates dataset validation, Spark-based city-wise pollution analysis, PM2.5 prediction using Machine Learning and a web dashboard. The current implementation provides a foundation for further cloud integration, security improvements and testing with official environmental datasets.