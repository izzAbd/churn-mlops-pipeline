# End-to-End Customer Churn Prediction System

An enterprise-grade Machine Learning solution designed to predict customer churn and recommend retention strategies. Unlike standard notebook projects, this system is **fully containerized (Docker)**, integrated with a **PostgreSQL database**, and served via a **FastAPI** endpoint.

## Business Goal
The primary objective is not just "accuracy" but **Business Value**. The model is optimized for **Recall** to minimize false negatives (missing at-risk customers) and provides actionable decision support for retention teams.

## System Architecture

```mermaid
graph LR
    A[Raw Data (Excel)] -->|ETL Pipeline| B(PostgreSQL DB)
    B -->|SQL Query| C{Preprocessing Pipeline}
    C -->|Feature Eng.| D[ML Model (Random Forest)]
    D -->|Prediction| E[FastAPI Endpoint]
    E -->|JSON Response| F[Client / Frontend]
---------------------------------------------
Tech Stack
Core: Python 3.9+

Containerization: Docker & Docker Compose

Database: PostgreSQL (running in container)

API Framework: FastAPI (with Swagger UI)

ML Libraries: Scikit-learn, Pandas, SQLAlchemy

Data Handling: pg8000 (Driver), ETL scripts
--------------------------------------------
Project structure :

├── src/
│   ├── data/            # Scripts for ETL (Load to DB, Fetch from DB)
│   ├── features/        # Feature Engineering logic
│   ├── models/          # Model training & prediction logic
│   └── api/             # FastAPI application
├── data/                # Raw and Processed data (Gitignored)
├── docker-compose.yml   # Multi-container orchestration
├── Dockerfile           # App container definition
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
----------------------------------------------
Prerequisites
Docker & Docker Compose installed.

(Optional) Python 3.9+ for local development.

1. Data Setup 
Note: The dataset is not included in the repo due to size/licensing.

Download the Telco Customer Churn dataset (e.g., from IBM or Kaggle).

Place the telco.xlsx file in: data/raw/telco.xlsx.

2. Run with Docker (Recommended) 
The entire system (App + Database) can be launched with a single command:
# Build and start services
docker-compose up --build
API: http://localhost:8000

Swagger UI: http://localhost:8000/docs

Database: Port 5433 (External access), 5432 (Internal)

Initialize Database 
Once the containers are running, open a new terminal to migrate data from Excel to PostgreSQL:

# Enter the app container
docker exec -it churn_api bash

# Run the ETL script
python src/data/load_to_db.py

Endpoint: POST /predict
Request Body:
{
  "tenure": 12,
  "MonthlyCharges": 70.5,
  "TotalCharges": 840.0,
  "Contract": "Month-to-month",
  "PaymentMethod": "Electronic check",
  "SeniorCitizen": 0
  // ... other features
}
