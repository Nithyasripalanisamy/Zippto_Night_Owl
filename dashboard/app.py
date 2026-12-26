
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    layout="wide"
)

st.title("Zippto Night Owl – Business Analysis")

# Load data
orders = pd.read_csv(
    "delivered_orders.zip",
    compression="zip"
)

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"],
    errors="coerce"
)

orders = orders.dropna(subset=["created_at_ist"])

orders["year"] = orders["created_at_ist"].dt.year

orders["delivered_minutes"] = pd.to_numeric(
    orders["delivered_minutes"], errors="coerce"
)

orders["promised_minutes"] = pd.to_numeric(
    orders["promised_minutes"], errors="coerce"
)

# Sidebar filters
st.sidebar.header("Filters")

years = sorted(orders["year"].dropna().unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All Years"] + years
)

if selected_year == "All Years":
    year_orders = orders.copy()
else:
    year_orders = orders[
        orders["year"] == selected_year
    ].copy()

# Date filter
min_date = year_orders["created_at_ist"].min().date()
max_date = year_orders["created_at_ist"].max().date()

start_date = st.sidebar.date_input(
    "Start Date",
    min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End Date",
    max_date,
    min_value=min_date,
    max_value=max_date
)

# City filter
selected_city = st.sidebar.multiselect(
    "Select City",
    sorted(year_orders["city"].dropna().unique())
)

# Apply filters
filtered_orders = year_orders[
    (year_orders["created_at_ist"].dt.date >= start_date) &
    (year_orders["created_at_ist"].dt.date <= end_date)
].copy()

if selected_city:
    filtered_orders = filtered_orders[
        filtered_orders["city"].isin(selected_city)
    ].copy()

# Business Overview
st.subheader("Overall Business Overview")

total_orders = len(filtered_orders)

day_orders = (
    filtered_orders["order_type"] == "Day"
).sum()

night_orders = (
    filtered_orders["order_type"] == "Night"
).sum()

night_share = (
    night_orders / total_orders * 100
    if total_orders > 0 else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Delivered Orders", f"{total_orders:,}")
col2.metric("Day Orders", f"{day_orders:,}")
col3.metric("Night Order Share", f"{night_share:.2f}%")

# Day vs Night Orders
st.subheader("Day vs Night Orders")

order_summary = (
    filtered_orders["order_type"]
    .value_counts()
    .reindex(["Day", "Night"], fill_value=0)
)

st.bar_chart(order_summary)

# On-Time Delivery
st.subheader("On-Time Delivery – Day vs Night")

valid_orders = filtered_orders.dropna(
    subset=["delivered_minutes", "promised_minutes"]
).copy()

valid_orders["on_time"] = (
    valid_orders["delivered_minutes"]
    <= valid_orders["promised_minutes"]
)

on_time_summary = (
    valid_orders.groupby("order_type")["on_time"]
    .mean()
    .mul(100)
    .reindex(["Day", "Night"])
)

on_time_summary = on_time_summary.fillna(0)

col1, col2 = st.columns(2)

col1.metric(
    "Day On-Time Delivery",
    f"{on_time_summary['Day']:.2f}%"
)

col2.metric(
    "Night On-Time Delivery",
    f"{on_time_summary['Night']:.2f}%"
)

st.bar_chart(on_time_summary)

# City-wise Orders
st.subheader("City-wise Delivered Orders")

city_summary = filtered_orders["city"].value_counts()

st.bar_chart(city_summary)

# Night Repeat Rate
st.subheader("Night Repeat Rate")

st.metric("Repeat Rate", "85.72%")

# Free Delivery Experiment
st.subheader("Free Delivery Experiment")

experiment_data = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Average Night Orders": [0.6501, 0.7467]
})

st.bar_chart(
    experiment_data.set_index("Group")
)

st.metric("Percentage Lift", "14.86%")

# Contribution Margin
st.subheader("Contribution Margin")

st.write("Day: ₹97.17 per order")
st.write("Night: -₹21.52 per order")

# Refund Rate
st.subheader("Refund Rate – Day vs Night")

refund_data = pd.DataFrame({
    "Order Type": ["Day", "Night"],
    "Refund Rate (%)": [1.81, 2.72]
})

st.bar_chart(
    refund_data.set_index("Order Type")
)
