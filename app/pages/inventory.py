import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Inventory", layout="wide")

st.title("📦 Inventory Management")

# -----------------------------
# Load Dataset
# -----------------------------
inventory = pd.read_csv("data/inventory.csv")

# -----------------------------
# KPIs
# -----------------------------
total_products = len(inventory)
total_stock = inventory["Stock"].sum()
avg_stock = inventory["Stock"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", total_products)
col2.metric("Total Stock", int(total_stock))
col3.metric("Average Stock", round(avg_stock, 2))

st.divider()

# -----------------------------
# Inventory Table
# -----------------------------
st.subheader("Inventory Dataset")

st.dataframe(inventory)

# -----------------------------
# Restock Alert
# -----------------------------
st.subheader("Restock Status")

inventory["Status"] = inventory.apply(
    lambda x: "⚠ Restock Required"
    if x["Stock"] < x["Reorder_Level"]
    else "✅ Stock Available",
    axis=1
)

st.dataframe(
    inventory[
        [
            "Product",
            "Stock",
            "Reorder_Level",
            "Status"
        ]
    ]
)

# -----------------------------
# Stock Chart
# -----------------------------
st.subheader("Current Stock")

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    inventory["Product"],
    inventory["Stock"]
)

plt.xticks(rotation=45)

st.pyplot(fig)

# -----------------------------
# Reorder Level Chart
# -----------------------------
st.subheader("Reorder Level")

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    inventory["Product"],
    inventory["Reorder_Level"]
)

plt.xticks(rotation=45)

st.pyplot(fig)

# -----------------------------
# Supplier Information
# -----------------------------
st.subheader("Suppliers")

st.dataframe(
    inventory[
        [
            "Product",
            "Supplier",
            "Warehouse"
        ]
    ]
)