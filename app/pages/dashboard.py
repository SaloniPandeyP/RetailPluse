import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard", layout="wide")

st.title("📊 RetailPulse Dashboard")

# Load Dataset
sales = pd.read_csv("data/sales(1).csv")

# ===============================
# KPI Section
# ===============================

total_sales = sales["Sales"].sum()
total_orders = sales["Order_ID"].nunique()
total_customers = sales["Customer_ID"].nunique()
total_products = sales["Product"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹ {total_sales:,.0f}")
col2.metric("Orders", total_orders)
col3.metric("Customers", total_customers)
col4.metric("Products", total_products)

st.divider()

# ===============================
# Monthly Sales
# ===============================

sales["Date"] = pd.to_datetime(sales["Date"])
sales["Month"] = sales["Date"].dt.month_name()

monthly_sales = sales.groupby("Month")["Sales"].sum()

st.subheader("Monthly Sales")

fig, ax = plt.subplots(figsize=(10,4))
monthly_sales.plot(kind="bar", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

# ===============================
# Category Wise Sales
# ===============================

st.subheader("Category Wise Sales")

category_sales = sales.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots(figsize=(8,4))
category_sales.plot(kind="bar", ax=ax)
st.pyplot(fig)

# ===============================
# Payment Method
# ===============================

st.subheader("Payment Method Distribution")

payment = sales["Payment_Method"].value_counts()

fig, ax = plt.subplots()
payment.plot(kind="pie", autopct="%1.1f%%", ax=ax)
ax.set_ylabel("")
st.pyplot(fig)

# ===============================
# Top Products
# ===============================

st.subheader("Top Products")

top_products = sales.groupby("Product")["Sales"].sum().sort_values(ascending=False)

st.dataframe(top_products)