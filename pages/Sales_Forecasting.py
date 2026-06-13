import streamlit as st
import joblib

st.title("🔮 Sales Forecasting")

try:
    model = joblib.load("models/sales_model.pkl")

    future_day = st.number_input(
        "Enter Future Day",
        min_value=1,
        value=30
    )

    prediction = model.predict([[future_day]])

    st.success(
        f"Predicted Sales = {prediction[0]:.2f}"
    )

except:
    st.warning("Train model first.")