# SYSTEM ARCHITECTURE

## 1. Overview
The Air Pollution Analysis Platform follows a modular architecture. It combines a web frontend, Flask backend, Apache Spark processing and a Machine Learning prediction model.

## 2. Architecture Diagram

```text
             USER
               |
               v
       WEB FRONTEND
      (HTML, CSS, JS)
               |
               v
        FLASK BACKEND
          (REST API)
               |
       +-------+-------+
       |       |       |
       v       v       v
   DATASET   SPARK    MACHINE
  VALIDATION PROCESSING LEARNING
       |       |       |
       v       v       v
    RAW CSV  PROCESSED  PM2.5
              CSV     PREDICTION
       |       |
       +---+---+
           |
           v
     WEB DASHBOARD
    Charts and Results
```

## 3. Architecture Components

### 3.1 Frontend Layer
The frontend is developed using HTML, CSS and JavaScript. It allows users to view pollution statistics, submit prediction inputs and view results.

### 3.2 Backend Layer
The Flask backend provides REST API endpoints. It receives frontend requests, validates inputs and communicates with the processing and prediction modules.

### 3.3 Data Processing Layer
Apache Spark processes the pollution dataset in local mode and calculates average pollutant concentrations for different cities.

### 3.4 Machine Learning Layer
The Random Forest Regression model estimates PM2.5 concentration using previous-day pollutant readings and city information.

### 3.5 Dataset Layer
The raw CSV dataset contains simulated air pollution records. The processed CSV file stores city-wise average pollution statistics.

### 3.6 Visualisation Layer
Chart.js displays city-wise pollution statistics on the web dashboard.

## 4. User Workflow

1. User opens the web dashboard.
2. Frontend requests dataset information from Flask.
3. Backend reads the dataset and returns summary information.
4. Spark processes the dataset and generates city-wise statistics.
5. Frontend displays pollution charts and statistics.
6. User enters previous-day pollutant readings.
7. Backend sends the input to the trained ML model.
8. The model returns an estimated PM2.5 concentration.
9. The frontend displays the prediction result.

## 5. Cloud Architecture Plan
The following cloud components are planned for future integration:

- Cloud storage: Google Cloud Storage or Amazon S3.
- Distributed processing: Google Cloud Dataproc or Amazon EMR.
- Application hosting: A suitable cloud application hosting service.
- Secure communication: HTTPS.
- Access management: Cloud IAM and appropriate access permissions.

**Current status:** The prototype runs locally. Actual cloud deployment and cloud service integration are pending.

## 6. Conclusion
The modular architecture separates frontend presentation, backend APIs, dataset processing and Machine Learning. This structure makes the prototype easier to maintain and extend towards cloud deployment.