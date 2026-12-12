# ==========================================================
# Stock Market Prediction System
# Streamlit Application
# ==========================================================

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Stock Market Prediction System",
    page_icon="📈",
    layout="centered"
)

# ==========================================================
# Load Trained Model
# ==========================================================

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "random_forest_model.pkl"

model = joblib.load(MODEL_PATH)

# ==========================================================
# Title
# ==========================================================

st.title("📈 Stock Market Prediction System")

st.write(
    """
Predict the **Closing Price** of Apple (AAPL) stock using a
Machine Learning model trained with the **Random Forest Regressor**.
"""
)

st.divider()

# ==========================================================
# User Inputs
# ==========================================================

st.subheader("Enter Stock Details")

open_price = st.number_input(
    "Open Price",
    min_value=0.0,
    format="%.2f"
)

high_price = st.number_input(
    "High Price",
    min_value=0.0,
    format="%.2f"
)

low_price = st.number_input(
    "Low Price",
    min_value=0.0,
    format="%.2f"
)

volume = st.number_input(
    "Volume",
    min_value=0,
    step=1000
)

year = st.number_input(
    "Year",
    min_value=2000,
    max_value=2100,
    value=2026
)

month = st.number_input(
    "Month",
    min_value=1,
    max_value=12,
    value=1
)

day = st.number_input(
    "Day",
    min_value=1,
    max_value=31,
    value=1
)

st.divider()

# ==========================================================
# Prediction
# ==========================================================

if st.button("Predict Closing Price"):

    input_data = pd.DataFrame(
        [[
            open_price,
            high_price,
            low_price,
            volume,
            year,
            month,
            day
        ]],
        columns=[
            "Open",
            "High",
            "Low",
            "Volume",
            "Year",
            "Month",
            "Day"
        ]
    )

    prediction = model.predict(input_data)[0]

    st.success(
        f"📈 Predicted Closing Price: **${prediction:.2f}**"
    )

st.divider()

st.caption(
    "Built using Python, Scikit-learn and Streamlit."
)