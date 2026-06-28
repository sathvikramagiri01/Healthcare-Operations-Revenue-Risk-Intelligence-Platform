# Healthcare Operations & Revenue Risk Intelligence Platform

## Project Overview

The **Healthcare Operations & Revenue Risk Intelligence Platform** is an end-to-end data analytics and machine learning project that analyzes hospital operations and predicts patient risk levels and insurance claim outcomes. The project demonstrates the complete machine learning lifecycle, from SQL-based data management and exploratory data analysis to model development, deployment, monitoring, and governance.

---

## Project Objectives

* Build a structured healthcare analytics database.
* Analyze patient demographics, hospital visits, and billing data.
* Predict patient visit risk levels (Low, Medium, High).
* Predict insurance claim outcomes (Paid, Pending, Rejected).
* Deploy trained machine learning models using FastAPI.
* Implement monitoring, drift detection, and governance for production readiness.

---

# Project Workflow

## Phase 1 – SQL Data Foundation

* Loaded healthcare datasets using Pandas.
* Created a relational SQLite database.
* Designed normalized tables:

  * Patients
  * Visits
  * Billing
* Implemented primary and foreign keys.
* Added database constraints and indexes.

---

## Phase 2 – Exploratory Data Analysis & Feature Engineering

Performed exploratory analysis to understand healthcare and financial trends.

### Data Analysis

* Missing value analysis
* Distribution analysis
* Outlier detection
* Department analysis
* Billing analysis
* Insurance provider analysis

### Feature Engineering

Created new features including:

* Visit Frequency
* Average Length of Stay per Patient
* Provider Rejection Rate
* Days Since Registration
* Visit Month
* Visit Day of Week

Generated the final modeling dataset (`model_table.csv`).

---

## Phase 3 – Machine Learning

Developed two classification models.

### Model 1 – Patient Risk Prediction

Predicts:

* Low Risk
* Medium Risk
* High Risk

### Model 2 – Insurance Claim Prediction

Predicts:

* Paid
* Pending
* Rejected

### Algorithms Used

* Logistic Regression
* Random Forest Classifier

---

## Phase 4 – Model Evaluation

Models were evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score
* Confusion Matrix

Business-focused evaluation emphasized:

* High-risk patient detection
* Rejected insurance claim detection

Feature importance analysis was also performed to improve model interpretability.

---

## Phase 5 – API Deployment

The trained models were deployed using **FastAPI**.

### API Endpoints

* `/health`
* `/predict/risk`
* `/predict/claim`

Deployment includes:

* Input validation
* Prediction logging
* Model version tracking

---

## Phase 6 – Monitoring & Governance

Implemented production-ready monitoring.

### Monitoring

* Missing value checks
* Category validation
* Numeric range monitoring

### Drift Detection

Generated:

* `drift_summary.csv`

### Governance

Documented:

* Assumptions
* Limitations
* Risks
* Retraining strategy

---

# Technologies Used

* Python
* SQL (SQLite)
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* FastAPI
* Uvicorn
* Joblib

---

#  Repository Contents

* SQL database
* Healthcare datasets
* Jupyter notebooks
* Machine learning models
* FastAPI deployment files
* Monitoring scripts
* Governance documentation
* Project report

---

#  Note

The trained model files (`risk_model.pkl` and `claim_model.pkl`) are not included in this repository due to GitHub web upload size limitations. The complete training pipeline is available in the notebooks, allowing the models to be reproduced.

---

#  Future Enhancements

* Docker deployment
* CI/CD pipeline
* Cloud deployment (AWS/Azure/OCI)
* Interactive dashboard using Power BI or Streamlit
* Real-time monitoring dashboard

---

#  Author

**sathvik ramagiri**

Associate Software Engineer | Data Analytics & Machine Learning Enthusiast

---

