import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customers", layout="wide")

st.title("👥 Customer Analytics")

# Load Dataset
customers = pd.read_csv("data/customers.csv")

# ==========================
# Customer KPIs
# ==========================

total_customers = len(customers)
avg_age = customers["Age"].mean()
total_spending = customers["Total_Spending"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", total_customers)
col2.metric("Average Age", f"{avg_age:.1f} Years")
col3.metric("Total Spending", f"₹ {total_spending:,.0f}")

st.divider()

# ==========================
# Customer Table
# ==========================

st.subheader("Customer Dataset")

st.dataframe(customers)

# ==========================
# Customer Segmentation
# ==========================

def segment_customer(x):

    if x >= 200000:
        return "Premium"

    elif x >= 80000:
        return "Regular"

    else:
        return "Low Value"


customers["Segment"] = customers["Total_Spending"].apply(segment_customer)

st.subheader("Customer Segments")

st.dataframe(customers[["Customer_ID",
                        "Name",
                        "Age",
                        "City",
                        "Total_Spending",
                        "Segment"]])

# ==========================
# Segment Distribution
# ==========================

segment_count = customers["Segment"].value_counts()

fig, ax = plt.subplots(figsize=(6,4))

segment_count.plot(kind="bar", ax=ax)

plt.title("Customer Segments")

st.pyplot(fig)

# ==========================
# Age vs Spending
# ==========================

st.subheader("Age vs Total Spending")

fig, ax = plt.subplots(figsize=(7,5))

for segment in customers["Segment"].unique():

    data = customers[customers["Segment"] == segment]

    ax.scatter(
        data["Age"],
        data["Total_Spending"],
        label=segment
    )

plt.xlabel("Age")

plt.ylabel("Total Spending")

plt.legend()

st.pyplot(fig)