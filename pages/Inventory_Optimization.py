import streamlit as st

st.title("📦 Inventory Optimization")

predicted_sales = st.number_input(
    "Predicted Sales",
    value=1000
)

safety_stock = predicted_sales * 0.20

recommended_inventory = predicted_sales + safety_stock

st.metric(
    "Recommended Inventory",
    int(recommended_inventory)
)