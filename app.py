import streamlit as st
import requests

st.title(" Crop Yield Prediction")

year = st.number_input("Year")
rainfall = st.number_input("Rainfall")
pesticides = st.number_input("Pesticides")
temp = st.number_input("Temperature")

if st.button("Predict"):

    url = url = "https://crop-yield-prediction-using-machine-reod.onrender.com/predict"

    data = {
        "year": int(year),
        "average_rain_fall_mm_per_year": float(rainfall),
        "pesticides_tonnes": float(pesticides),
        "avg_temp": float(temp)
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        st.success(f"Predicted Yield: {result['predicted_crop_yield']}")
    else:
        st.error("API Error")