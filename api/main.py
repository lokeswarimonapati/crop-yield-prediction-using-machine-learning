from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

app = FastAPI()

# Correct model path
MODEL_PATH = "models/compressed/crop_yield_model.pkl"

print("Loading model from:", MODEL_PATH)

model = joblib.load(MODEL_PATH)


class InputData(BaseModel):
    year: int
    average_rain_fall_mm_per_year: float
    pesticides_tonnes: float
    avg_temp: float


@app.get("/")
def home():
    return {"message": "Crop Yield Prediction API is running"}


@app.post("/predict")
def predict(data: InputData):
    input_array = np.array([[
        data.year,
        data.average_rain_fall_mm_per_year,
        data.pesticides_tonnes,
        data.avg_temp
    ]])

    prediction = model.predict(input_array)

    return {
        "predicted_crop_yield": float(prediction[0])
    }