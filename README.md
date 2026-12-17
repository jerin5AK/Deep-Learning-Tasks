
# FastAPI Customer Support Classifier

## Project Description

A FastAPI application to predict customer support ticket category, priority and confidence.

## Features

- POST /predict
- GET /health
- POST /predict-batch
- Pydantic validation
- Model loaded once at startup
- Automated testing

## Installation

```bash
pip install -r requirements.txt
```

## Run Application

```bash
uvicorn main:app --reload
```

## Swagger Documentation

http://127.0.0.1:8000/docs

## Health Check

```bash
curl http://127.0.0.1:8000/health
```

## Prediction

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d "{\"text\":\"I was charged twice\"}"
```

Expected Response:

```json
{
  "category": "Billing",
  "priority": "High",
  "confidence": 0.93
}
```

## Run Tests

```bash
pytest -v
```

## Batch Prediction

POST /predict-batch accepts multiple support tickets.
