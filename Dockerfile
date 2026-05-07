FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn scikit-learn joblib

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]