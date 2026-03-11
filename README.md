# Crop Yield Prediction using Machine Learning

This project predicts crop yield using environmental and agricultural
data such as rainfall, pesticide usage, and temperature.

## Technologies

- Python
- Pandas
- Scikit-Learn
- Random Forest
- FastAPI
- Machine Learning

## Project Pipeline

EDA → Data Preprocessing → Feature Engineering → Model Training → Model Evaluation → API Deployment

## Run Model Training

python src/train_model.py

## Run API

uvicorn api.main:app --reload
