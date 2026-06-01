# AI-Powered Credit Risk Intelligence Platform

## Overview

This project is an end-to-end Credit Risk Intelligence Platform built using the Home Credit Default Risk dataset.

The platform combines:

- Machine Learning for default prediction
- Explainable AI using SHAP
- LLM-powered natural language analytics
- Business Rules Generation
- Interactive Streamlit Dashboard
- Dockerized Deployment

The objective is to help financial institutions make faster, more transparent, and data-driven lending decisions.

---

## Business Problem

Banks need to identify customers who are likely to default while maintaining transparency in lending decisions.

This platform provides:

- Default risk prediction
- Customer-level explanations
- Portfolio risk monitoring
- Natural language data exploration
- Business-readable risk rules

---

## Key Features

### Customer Risk Prediction

Predict customer default probability using a LightGBM model.

Outputs include:

- Default probability
- Risk band
- Lending recommendation

### Portfolio Analytics

Analyze portfolio-level risk through:

- Customer distribution
- Default rate
- Income analysis
- Credit exposure metrics

### Model Explainability

SHAP-based explainability provides:

- Global feature importance
- Customer-level risk drivers
- Transparent model decisions

### SQL Analytics

Run business analytics directly on the SQLite database through predefined SQL queries.

Examples:

- Total customers
- Average income
- Default statistics
- Risk segment analysis

### Talk-To-Data (LLM Powered)

Users can ask questions in natural language.

Example:

> Show average income by gender

Workflow:

Natural Language Question  
→ GPT-4.1-mini  
→ SQL Generation  
→ SQLite Execution  
→ Results Display

### Business Rules Engine

Generates human-readable business rules based on model insights.

Example rules:

- EXT_SOURCE_3 < 0.30 → High Risk
- avg_payment_delay > 30 → High Risk
- AMT_INCOME_TOTAL > 300000 → Low Risk

---

## System Architecture

![Architecture Diagram](documents/architecture_diagram.png)

High-Level Flow:

Dataset  
→ Data Processing  
→ Feature Engineering  
→ LightGBM Model  
→ SHAP Explainability & Business Rules  
→ SQLite Database  
→ Streamlit Dashboard

---

## Technology Stack

| Component | Technology |
|------------|------------|
| Dashboard | Streamlit |
| ML Model | LightGBM |
| Explainability | SHAP |
| Database | SQLite |
| LLM | GPT-4.1-mini |
| Data Processing | Pandas |
| Deployment | Docker |

---

## Model Performance

| Metric | Value |
|----------|----------|
| ROC-AUC | 0.7700 |
| PR-AUC | 0.2627 |
| Accuracy | 77.25% |
| Precision | 19.98% |
| Recall | 60.52% |
| F1 Score | 30.05% |

The model prioritizes recall to identify risky customers while maintaining strong overall discrimination performance.

---

## Dashboard Modules

1. Overview
2. Customer Prediction
3. Portfolio Analytics
4. Model Explainability
5. SQL Analytics
6. Talk-To-Data
7. Customer Explainability
8. Business Rules Engine

---

## Project Structure

```text
credit_risk_platform/

├── dashboard/
├── documents/
├── models/
├── sql/
├── src/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

## Dashboard Screenshots

### Overview
![Overview](documents/screenshots/overview.png)

### Customer Prediction
![Customer Prediction](documents/screenshots/customer_prediction.png)

### Portfolio Analytics
![Portfolio Analytics](documents/screenshots/portfolio_analytics.png)

### Model Explainability
![Model Explainability](documents/screenshots/model_explainability.png)

### SQL Analytics
![SQL Analytics](documents/screenshots/sql_analytics.png)

### Talk-To-Data
![Talk To Data](documents/screenshots/talk_to_data.png)

### Customer Explainability
![Customer Explainability](documents/screenshots/customer_explainability.png)

### Business Rules Engine
![Business Rules](documents/screenshots/business_rules.png)

---

## Dataset Setup

This project uses the Home Credit Default Risk dataset.

Download the dataset from Kaggle:

https://www.kaggle.com/competitions/home-credit-default-risk

Place the required CSV files inside the `data/` directory.

Required files:

- application_train.csv
- application_test.csv
- bureau.csv
- bureau_balance.csv
- previous_application.csv
- installments_payments.csv
- POS_CASH_balance.csv
- credit_card_balance.csv

---

## Reproducing the Pipeline

### 1. Build Features

Run the feature engineering pipeline to generate:

```text
data/train_fe.csv
```

### 2. Train Model

```bash
python -m src.ml.train
```

Generates:

```text
models/lightgbm_credit_risk.pkl
models/encoders.pkl
models/categorical_cols.pkl
```

### 3. Evaluate Model

```bash
python -m src.ml.evaluate
```

### 4. Generate Business Rules

```bash
python -m src.ml.generate_rules
```

Generates:

```text
data/business_rules.csv
```

### 5. Build SQLite Database

Run the database creation pipeline to generate:

```text
data/credit_risk.db
```

---

## Running the Project

### Clone Repository

```bash
git clone <repository-url>
cd credit_risk_platform
```

### Create Environment File

```bash
cp .env.example .env
```

Add:

```env
OPENAI_API_KEY=your_api_key
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Dashboard

```bash
streamlit run dashboard/app.py
```

Or run using Docker:

```bash
docker compose up --build
```

Open:

```text
http://localhost:8501
```

---

## Future Improvements

- MLflow experiment tracking
- Real-time monitoring
- AWS deployment
- FastAPI service layer
- Automated retraining pipeline

---

## Author

Dhanush Kumar

NeoStats Analytics – AI Engineer Assignment