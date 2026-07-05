import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RetailPulse",
    page_icon="🛒",
    layout="wide"
)

sales = pd.read_csv("data/sales(1).csv")
customers = pd.read_csv("data/customers.csv")
inventory = pd.read_csv("data/inventory.csv")

total_sales = sales["Sales"].sum()
total_customers = customers["Customer_ID"].nunique()
total_products = inventory["Product"].nunique()
total_revenue = sales["Sales"].sum()

st.sidebar.title("📂 Navigation")
st.sidebar.success("Select a page from the sidebar.")

st.title("🛒 RetailPulse")

st.subheader(
    "AI-Powered Customer Analytics & Demand Forecasting Platform"
)

st.markdown("---")

st.write("""
Welcome to the **RetailPulse Dashboard**.

This project helps retail businesses make smarter decisions using
Data Science and Machine Learning.

### Features

- 📈 Demand Forecasting
- 👥 Customer Segmentation
- 🔄 Churn Prediction
- 📦 Inventory Optimization
- 📊 Interactive Dashboard
""")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"₹{total_sales:,.2f}"
)

col2.metric(
    "Customers",
    total_customers
)

col3.metric(
    "Products",
    total_products
)

col4.metric(
    "Revenue",
    f"₹{total_revenue:,.2f}"
)

st.markdown("---")

st.info(
    "➡️ Use the left sidebar to open Dashboard, "
    "Forecast, Customers and Inventory pages."
)