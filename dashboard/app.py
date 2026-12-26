
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    layout="wide"
)

st.title("Zippto Night Owl – Business Analysis")

# Load delivered orders from ZIP file
orders = pd.read_csv(
    "delivered_orders.zip",
    compression="zip"
)

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"],
    errors="coerce"
)

st.sidebar.header("Filters")

# City filter
selected_city = st.sidebar.multiselect(
    "Select City",
    options=sorted(orders["city"].dropna().unique()),
    default=[]
)

filtered_orders = (
    orders[orders["city"].isin(selected_city)].copy()
    if selected_city else orders.copy()
)

# Date filter
start_date = st.sidebar.date_input(
    "Start Date",
    orders["created_at_ist"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    orders["created_at_ist"].max().date()
)

filtered_orders = filtered_orders[
    (filtered_orders["created_at_ist"].dt.date >= start_date) &
    (filtered_orders["created_at_ist"].dt.date <= end_date)
].copy()

# Business overview
st.subheader("Overall Business Overview")

col1, col2, col3 = st.columns(3)

total_orders = len(filtered_orders)

night_orders = len(
    filtered_orders[
        filtered_orders["order_type"] == "Night"
    ]
)

night_share = (
    night_orders / total_orders * 100
    if total_orders > 0 else 0
)

col1.metric("Total Delivered Orders", f"{total_orders:,}")
col2.metric("Night Orders", f"{night_orders:,}")
col3.metric("Night Order Share", f"{night_share:.2f}%")

# Day vs Night orders
st.subheader("Day vs Night Orders")

order_summary = filtered_orders["order_type"].value_counts()
st.bar_chart(order_summary)

# On-time delivery
st.subheader("On-Time Delivery – Day vs Night")

filtered_orders["on_time"] = (
    filtered_orders["delivered_minutes"]
    <= filtered_orders["promised_minutes"]
)

on_time_summary = (
    filtered_orders.groupby("order_type")["on_time"].mean() * 100
)

st.bar_chart(on_time_summary)

# City-wise orders
st.subheader("City-wise Delivered Orders")

city_summary = filtered_orders["city"].value_counts()
st.bar_chart(city_summary)

# Night repeat rate
st.subheader("Night Repeat Rate")

st.metric("Repeat Rate", "85.72%")

# Free delivery experiment
st.subheader("Free Delivery Experiment")

experiment_data = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Average Night Orders": [0.6501, 0.7467]
})

st.bar_chart(
    experiment_data.set_index("Group")
)

st.metric("Percentage Lift", "14.86%")

# Contribution margin
st.subheader("Contribution Margin")

st.write("Day: ₹97.17 per order")
st.write("Night: -₹21.52 per order")

# Refund rate
st.subheader("Refund Rate – Day vs Night")

refund_data = pd.DataFrame({
    "Order Type": ["Day", "Night"],
    "Refund Rate (%)": [1.81, 2.72]
})

st.bar_chart(
    refund_data.set_index("Order Type")
)
