import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    layout="wide"
)

st.title("Zippto Night Owl – Business Analysis")

conn = sqlite3.connect("output/zippto_analysis.db")

orders = pd.read_sql_query(
    "SELECT * FROM delivered_orders", conn
)
st.sidebar.header("Filters")

selected_city = st.sidebar.multiselect(
    "Select City",
    options=sorted(orders["city"].unique()),
    default=[]
)

orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"],
    errors="coerce"
)
filtered_orders = orders[
    orders["city"].isin(selected_city)
] if selected_city else orders.copy()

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
]
st.subheader("Overall Business Overview")

col1, col2, col3 = st.columns(3)

total_orders = len(filtered_orders)
night_orders = len(
    filtered_orders[filtered_orders["order_type"] == "Night"]
)

night_share = (
    night_orders / total_orders * 100
    if total_orders > 0 else 0
)

col1.metric("Total Delivered Orders", f"{total_orders:,}")
col2.metric("Night Orders", f"{night_orders:,}")
col3.metric("Night Order Share", f"{night_share:.2f}%")

st.subheader("Day vs Night Orders")

order_summary = filtered_orders["order_type"].value_counts()

st.bar_chart(order_summary)
st.subheader("On-Time Delivery – Day vs Night")

on_time_data = filtered_orders.copy()

on_time_data["on_time"] = (
    on_time_data["delivered_minutes"]
    <= on_time_data["promised_minutes"]
)

on_time_summary = (
    on_time_data.groupby("order_type")["on_time"].mean() * 100
)

st.bar_chart(on_time_summary)


st.subheader("City-wise Delivered Orders")

city_summary = filtered_orders["city"].value_counts()

st.bar_chart(city_summary)

st.subheader("Night Repeat Rate")

st.metric("Repeat Rate", "85.72%")

st.subheader("Free Delivery Experiment")

st.write("Control Average:", 0.6501)
st.write("Free Delivery Average:", 0.7467)
st.metric("Percentage Lift", "14.86%")

st.subheader("Contribution Margin")


st.write("Day: ₹97.17 per order")
st.write("Night: -₹21.52 per order")
st.subheader("Refund Rate – Day vs Night")

refund_data = pd.DataFrame({
    "Order Type": ["Day", "Night"],
    "Refund Rate (%)": [1.81, 2.72]
})

st.bar_chart(
    refund_data.set_index("Order Type")
)
st.subheader("Night Repeat Rate")

st.metric("Repeat Rate", "85.72%")

st.subheader("Free Delivery Experiment")

experiment_data = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Average Night Orders": [0.6501, 0.7467]
})

st.bar_chart(
    experiment_data.set_index("Group")
)

st.metric("Percentage Lift", "14.86%")