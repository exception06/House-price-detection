import streamlit as st
import pandas as pd
import joblib
import numpy as np
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "..", "model", "model.pkl")

model = joblib.load(MODEL_PATH)

st.title("House Price Prediction")
st.markdown("Enter the house details below to estimate the price.")

# Inputs
area = st.number_input(
    "Area (sq ft)",
    min_value=1600,
    max_value=16000,
    value=5000,
    step=50
)

bedrooms = st.slider(
    "Bedrooms",
    min_value=1,
    max_value=5,
    value=3
)

bathrooms = st.slider(
    "Bathrooms",
    min_value=1,
    max_value=5,
    value=2
)

stories = st.slider(
    "Stories",
    min_value=1,
    max_value=5,
    value=2
)

mainroad = st.selectbox(
    "Main Road Access",
    ["Yes", "No"]
)

guestroom = st.selectbox(
    "Guest Room",
    ["Yes", "No"]
)

basement = st.selectbox(
    "Basement",
    ["Yes", "No"]
)

hotwaterheating = st.selectbox(
    "Hot Water Heating",
    ["Yes", "No"]
)

airconditioning = st.selectbox(
    "Air Conditioning",
    ["Yes", "No"]
)

parking = st.slider(
    "Parking Spaces",
    min_value=0,
    max_value=5,
    value=1
)

prefarea = st.selectbox(
    "Preferred Area",
    ["Yes", "No"]
)

furnishing = st.selectbox(
    "Furnishing Status",
    [
        "Furnished",
        "Semi-Furnished",
        "Unfurnished"
    ]
)

# Create dataframe
input_df = pd.DataFrame({
    "area": [np.log1p(area)],
    "bedrooms": [bedrooms],
    "bathrooms": [bathrooms],
    "stories": [stories],
    "mainroad": [1 if mainroad == "Yes" else 0],
    "guestroom": [1 if guestroom == "Yes" else 0],
    "basement": [1 if basement == "Yes" else 0],
    "hotwaterheating": [1 if hotwaterheating == "Yes" else 0],
    "airconditioning": [1 if airconditioning == "Yes" else 0],
    "parking": [parking],
    "prefarea": [1 if prefarea == "Yes" else 0],
    "furnished": [1 if furnishing == "Furnished" else 0],
    "semi-furnished": [1 if furnishing == "Semi-Furnished" else 0],
    "unfurnished": [1 if furnishing == "Unfurnished" else 0],
})

def format_indian_price(amount):
    amount = round(amount)
    s = str(abs(amount))
    sign = "-" if amount < 0 else ""

    if len(s) <= 3:
        return f"{sign}{s}"

    last_three = s[-3:]
    rest = s[:-3]
    pairs = [rest[max(i - 2, 0):i] for i in range(len(rest), 0, -2)][::-1]

    return f"{sign}{','.join(pairs)},{last_three}"


if st.button("Predict Price"):
    prediction_log = model.predict(input_df)[0]
    predicted_price = np.expm1(prediction_log)

    st.metric(
        label="Predicted Price",
        value=f"₹ {format_indian_price(predicted_price)}"
    )
