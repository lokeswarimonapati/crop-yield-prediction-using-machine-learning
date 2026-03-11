# src/test_model.py

import pandas as pd
import joblib

# Load model
model = joblib.load("models/crop_yield_model.pkl")

# Load features and label encoders
features = joblib.load("models/features.pkl")
label_encoders = joblib.load("models/label_encoders.pkl")

# Load new dataset
df = pd.read_csv("data/final_crop_dataset.csv")
df.columns = df.columns.str.strip()

# Drop index column if exists
if 'unnamed: 0' in df.columns:
    df = df.drop('unnamed: 0', axis=1)

# Encode categorical columns using saved encoders
for col, le in label_encoders.items():
    if col in df.columns:
        df[col] = le.transform(df[col])

# Select numeric columns and keep only training features
X_test = df[features]

# Predict
predictions = model.predict(X_test)

# Print first 10 predictions
print("First 10 predicted crop yields:", predictions[:10])
