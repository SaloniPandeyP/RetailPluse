import streamlit as st
import pandas as pd

st.set_page_config(page_title="Demand Forecast", layout="wide")

st.title("📈 Demand Forecasting")

st.write("Enter product details to estimate future sales.")

st.markdown("---")

# User Input

quantity = st.number_input(
    "Quantity",
    min_value=1,
    max_value=100,
    value=5
)

discount = st.slider(
    "Discount (%)",
    0,
    50,
    10
)

price = st.number_input(
    "Unit Price (₹)",
    min_value=100,
    value=1000
)

st.markdown("---")

if st.button("Predict Sales"):

    predicted_sales = quantity * price * (1 - discount/100)

    st.success("Prediction Completed")

    st.metric(
        "Predicted Sales",
        f"₹ {predicted_sales:,.2f}"
    )