# \# Large-Scale Air Pollution Analysis and Environmental Risk Prediction Using Distributed Computing

# 

# \## Project Overview

# 

# This project is a local prototype for analysing air pollution data and predicting PM2.5 concentration using machine learning and distributed data processing.

# 

# It provides a web-based dashboard to explore pollution statistics for Bengaluru, Davanagere and Mysuru.

# 

# \## Objectives

# 

# \- Analyse air pollution measurements across multiple cities.

# \- Process pollution datasets using Apache Spark.

# \- Predict PM2.5 concentration using Random Forest Regression.

# \- Demonstrate simplified PM2.5-based AQI categorisation.

# \- Present pollution information through a web dashboard.

# \- Explore a proposed public-cloud architecture.

# 

# \## Technologies Used

# 

# | Component | Technology |

# |---|---|

# | Programming Language | Python |

# | Backend | Flask |

# | Frontend | HTML, CSS, JavaScript |

# | Machine Learning | Scikit-learn |

# | Algorithm | Random Forest Regression |

# | Data Processing | Apache Spark |

# | Data Analysis | Pandas, NumPy |

# | Model Storage | Joblib |

# | Data Storage | CSV files |

# | Proposed Cloud Platform | Google Cloud Platform |

# 

# \## Project Features

# 

# 1\. City-wise air pollution analysis.

# 2\. PM2.5 concentration prediction.

# 3\. Simplified AQI category demonstration.

# 4\. Dataset validation.

# 5\. Apache Spark data processing.

# 6\. Automated API testing.

# 7\. Basic security configuration.

# 

# \## Project Structure

# 

# ```text

# Cloud-Air-Pollution-Analysis/

# │

# ├── backend/

# │   ├── app.py

# │   ├── security\_config.py

# │   ├── services/

# │   └── utils/

# │

# ├── frontend/

# │   ├── index.html

# │   ├── css/

# │   └── js/

# │

# ├── datasets/

# │   ├── raw/

# │   └── processed/

# │

# ├── ml\_models/

# │   ├── pollution\_prediction.py

# │   └── pm25\_prediction\_model.pkl

# │

# ├── spark\_jobs/

# │   └── spark\_processing.py

# │

# ├── cloud\_storage/

# ├── database/

# ├── docs/

# ├── reports/

# ├── tests/

# │

# ├── requirements.txt

# ├── README.md

# └── .gitignore

# ```

# 

# \## Installation and Execution

# 

# \### 1. Create and activate virtual environment

# 

# ```powershell

# py -m venv venv

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### 2. Install dependencies

# 

# ```powershell

# python -m pip install -r requirements.txt

# ```

# 

# \### 3. Start the Flask backend

# 

# From the project root:

# 

# ```powershell

# python -m backend.app

# ```

# 

# Backend URL:

# 

# `http://127.0.0.1:5000`

# 

# \### 4. Start the frontend

# 

# Open another PowerShell terminal:

# 

# ```powershell

# py -m http.server 5500 --directory frontend

# ```

# 

# Dashboard URL:

# 

# `http://127.0.0.1:5500/index.html`

# 

# \### 5. Run Apache Spark processing

# 

# Configure JAVA\_HOME and SPARK\_HOME for your local environment, then execute:

# 

# ```powershell

# python spark\_jobs/spark\_processing.py

# ```

# 

# \### 6. Run automated tests

# 

# ```powershell

# python -m unittest discover -s tests -v

# ```

# 

# \## Machine Learning Evaluation

# 

# The Random Forest Regression model was evaluated using chronological train-test splitting.

# 

# | Metric | Result |

# |---|---:|

# | Training records | 69 |

# | Testing records | 18 |

# | MAE | 8.05 |

# | RMSE | 9.15 |

# | R² Score | 0.65 |

# 

# These are preliminary results from a small simulated dataset.

# 

# \## Testing Results

# 

# \- Automated API tests: 10 passed.

# \- Dashboard loading: Successful.

# \- PM2.5 prediction: Tested successfully.

# \- Simplified AQI demonstration: Tested successfully.

# \- Spark processing: Completed successfully.

# 

# \## Dataset Information

# 

# The current project uses a simulated sample air pollution dataset containing 90 records for three cities.

# 

# It includes PM2.5, PM10, CO, NO2, SO2 and O3 measurements.

# 

# The dataset is not official CPCB measurement data.

# 

# \## Cloud Architecture

# 

# Google Cloud Platform is considered as the proposed public-cloud platform.

# 

# Potential services include:

# 

# \- Google Cloud Storage

# \- Google Cloud Dataproc

# \- Google Cloud Run

# \- Google Cloud IAM

# \- Google Cloud Logging

# 

# The current implementation runs locally. Actual Google Cloud deployment has not yet been performed.

# 

# \## Limitations

# 

# \- The dataset is simulated and relatively small.

# \- The model requires evaluation with larger real-world datasets.

# \- AQI categorisation is a simplified PM2.5-based demonstration, not the complete CPCB AQI methodology.

# \- Actual public-cloud deployment is future work.

# 

# \## Conclusion

# 

# The project demonstrates how machine learning, Apache Spark and web technologies can be combined to analyse air pollution data and predict PM2.5 concentration through a local web-based prototype.

