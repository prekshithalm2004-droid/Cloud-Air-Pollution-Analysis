\# MACHINE LEARNING MODEL EVALUATION REPORT



\## Project Title

Large-Scale Air Pollution Analysis and Environmental Risk Prediction Using Distributed Computing



\## 1. Introduction



This report presents the evaluation of a Random Forest Regression model developed to predict PM2.5 concentration using previous-day air pollution measurements.



\## 2. Dataset Details



\- Dataset: Sample Air Pollution Dataset

\- Total records: 90

\- Number of cities: 3

\- Pollutants: PM2.5, PM10, CO, NO2, SO2 and O3

\- Dataset type: Simulated sample data

\- Target variable: Current-day PM2.5 concentration



\## 3. Machine Learning Algorithm



Random Forest Regression is used for PM2.5 prediction.



The model uses the following input features:

\- City code

\- Previous-day PM2.5

\- Previous-day PM10

\- Previous-day CO

\- Previous-day NO2

\- Previous-day SO2

\- Previous-day O3



\## 4. Training and Testing



The dataset was divided chronologically to avoid randomly mixing earlier and later dates.



\- Training split: 80% of dates

\- Testing split: 20% of dates

\- Training records: 69

\- Testing records: 18

\- Number of decision trees: 100

\- Random state: 42



\## 5. Model Evaluation Results



| Evaluation Metric | Result |

|---|---:|

| Mean Absolute Error (MAE) | 8.05 |

| Root Mean Squared Error (RMSE) | 9.15 |

| R² Score | 0.65 |



The MAE indicates an average absolute prediction error of approximately 8.05 µg/m³. The R² score indicates that the model explains approximately 65% of the variation in the test data.



\## 6. Conclusion



The Random Forest Regression model was successfully trained and evaluated using chronological train-test splitting. The trained model was saved and integrated with the Flask backend for PM2.5 prediction through the dashboard.



The results are preliminary because the dataset is small and simulated. Further evaluation using larger real-world air pollution datasets is required before making real-world accuracy claims.

