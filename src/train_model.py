import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "crop_yield_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "crop_yield_model.pkl")

# Load dataset
print(f"Loading dataset from: {DATA_PATH}")
df = pd.read_csv(DATA_PATH)
print(f"Columns in CSV: {df.columns}")

# Target column in your CSV
TARGET = 'hg/ha_yield'

# Features
FEATURES = ['year', 'average_rain_fall_mm_per_year', 'pesticides_tonnes', 'avg_temp']

X = df[FEATURES]
y = df[TARGET]

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)
print("Model trained successfully.")

# Save model
os.makedirs(os.path.join(BASE_DIR, "..", "models"), exist_ok=True)
joblib.dump(model, MODEL_PATH)
print(f"Saved model at: {MODEL_PATH}")
