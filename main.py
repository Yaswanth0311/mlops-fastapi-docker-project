from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Create FastAPI app
app = FastAPI()

# Load model
model = joblib.load("model.pkl")

# Input structure
class IrisInput(BaseModel):
    feature1: float
    feature2: float
    feature3: float
    feature4: float

# Home route
@app.get("/")
def home():
    return {"message": "MLOps API Running"}

# Prediction route
@app.post("/predict")
def predict(data: IrisInput):

    features = [[
        data.feature1,
        data.feature2,
        data.feature3,
        data.feature4
    ]]

    prediction = model.predict(features)

    return {
        "prediction": int(prediction[0])
    }