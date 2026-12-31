# CLOUD DEPLOYMENT DOCUMENTATION

## 1. Introduction
This document describes the planned cloud deployment architecture for the Large-Scale Air Pollution Analysis and Environmental Risk Prediction project.

The project uses Google Cloud Platform (GCP) as its proposed cloud provider.

## 2. Cloud Platform
**Selected Platform:** Google Cloud Platform (GCP)

## 3. Cloud Services

| Cloud Service | Purpose |
|---|---|
| Google Cloud Storage | Store air pollution datasets |
| Google Cloud Dataproc | Execute Apache Spark processing jobs |
| Google Cloud Run | Host the Flask backend application |
| Google Cloud IAM | Manage access permissions |
| Cloud Logging | Monitor application logs |

## 4. Proposed Deployment Architecture

1. Pollution datasets are uploaded to Google Cloud Storage.
2. Google Cloud Dataproc reads the datasets.
3. Apache Spark processes the pollution records.
4. Processed results are stored in cloud storage.
5. The Flask application is deployed using Google Cloud Run.
6. Users access the application through the web dashboard.

## 5. Cloud Storage Design
The proposed storage structure is:

```text
air-pollution-bucket/
│
├── raw/
│   └── sample_air_pollution.csv
│
├── processed/
│   └── city_pollution_analysis.csv
│
└── models/
    └── pm25_prediction_model.pkl
```

## 6. Security Plan
- Use IAM permissions to control access.
- Avoid storing passwords and secret keys in source code.
- Use HTTPS for communication.
- Restrict access to cloud storage.
- Monitor application logs.
- Validate uploaded datasets and API inputs.

## 7. Current Implementation Status

| Component | Status |
|---|---|
| Flask backend | Implemented locally |
| Web dashboard | Implemented locally |
| Apache Spark | Tested in local mode |
| Machine Learning model | Implemented locally |
| Cloud storage configuration | Prepared locally |
| Google Cloud Storage connection | Pending |
| Google Cloud Dataproc deployment | Pending |
| Google Cloud Run deployment | Pending |
| Cloud IAM configuration | Pending |

## 8. Conclusion
The project has a local working prototype and a proposed Google Cloud deployment architecture. Cloud integration can be performed in a future stage when suitable cloud resources and access permissions are available.