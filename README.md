# MLOps FastAPI Docker Project

## Project Overview
This is a beginner MLOps project where a machine learning model is trained and deployed using FastAPI and Docker.

## Features
- ML model training using Scikit-learn
- FastAPI prediction APIs
- Swagger API testing
- Docker containerization
- Real-time prediction serving

## Tech Stack
- Python
- FastAPI
- Scikit-learn
- Docker

## Run Locally

### Install dependencies
```bash
pip install fastapi uvicorn scikit-learn joblib
```

### Run API
```bash
uvicorn main:app --reload
```

### Docker Build
```bash
docker build -t mlops-project .
```

### Run Docker Container
```bash
docker run -p 8000:8000 mlops-project
```

## API Endpoint
```bash
POST /predict
```

## Author
Yaswanth Kondabattula