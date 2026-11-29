# Production ML System - Customer Churn Prediction

## Problem Statement

Predict whether a telecom customer will churn before the next billing cycle.

## Dataset

Telco Customer Churn Dataset

https://www.kaggle.com/datasets/blastchar/telco-customer-churn

## Project Structure

ml-system-churn-prediction/

## Installation

pip install -r requirements.txt

# Create Environment
python -m venv venv

# Activate
venv\Scripts\activate

## Train Model

python src/train.py

## Evaluate Model

python src/evaluate.py

## Run API

uvicorn serving.app:app --reload

# Benchmark API
python benchmark.py

# Run Tests
pytest tests/

## Health Check

http://localhost:8000/health

## Prediction Endpoint

http://localhost:8000/predict


## Docker Deployment

Build Image

```bash
docker build -t churn-prediction-api .
```

Run Container

```bash
docker run -p 8000:8000 churn-prediction-api
```

Swagger UI

```text
http://localhost:8000/docs
```

Health Endpoint

```text
http://localhost:8000/health
```