\# FINAL PROJECT TESTING REPORT



\## Project Title

Large-Scale Air Pollution Analysis and Environmental Risk Prediction Using Distributed Computing



\## 1. Introduction



This report describes the testing performed on the air pollution analysis and environmental risk prediction prototype. The purpose of testing is to verify the functionality of the frontend, backend, machine learning model, data processing and API endpoints.



\## 2. Testing Environment



\- Operating System: Windows

\- Programming Language: Python

\- Backend Framework: Flask

\- Frontend: HTML, CSS and JavaScript

\- Machine Learning: Random Forest Regression

\- Distributed Processing: Apache Spark

\- Dataset: Simulated Air Pollution Dataset

\- Database: CSV-based data storage



\## 3. Functional Testing



| Test Case | Expected Result | Status |

|---|---|---|

| Dashboard loading | Dashboard opens successfully | PASS |

| Dataset summary | Displays 90 records and 3 cities | PASS |

| City-wise analysis | Displays pollution statistics | PASS |

| PM2.5 prediction | Displays predicted PM2.5 value | PASS |

| AQI category | Displays correct simplified category | PASS |

| Backend health | Returns healthy status | PASS |

| Invalid prediction input | Rejects invalid values | PASS |



\## 4. Machine Learning Testing



The Random Forest Regression model was trained using chronological train-test splitting.



Evaluation results:



\- Training records: 69

\- Testing records: 18

\- MAE: 8.05

\- RMSE: 9.15

\- R² Score: 0.65



\## 5. API Testing



Automated API testing was performed using Python unittest.



Total automated tests: 10



Passed tests: 10



Failed tests: 0



Result: All 10 automated API tests passed.



\## 6. Apache Spark Testing



Apache Spark was used to process the simulated air pollution dataset and calculate city-wise average pollutant values.



The processing completed successfully and generated the following output file:



datasets/processed/city\_pollution\_analysis.csv



The output contains average pollution measurements for Bengaluru, Davanagere and Mysuru.



\## 7. Error Handling and Validation



The application includes validation for:

\- Missing input values

\- Invalid city names

\- Negative pollutant values

\- NaN and infinite numerical values

\- Invalid API requests



\## 8. Conclusion



The local project prototype was tested successfully. The frontend dashboard, Flask backend, PM2.5 prediction, simplified AQI category demonstration and Spark data processing were verified.



All 10 automated API tests passed.



The project currently uses simulated sample data and local execution. Actual cloud deployment and evaluation using official real-world datasets remain future work.

