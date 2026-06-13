import streamlit as st
import pandas as pd

st.title("📈 Dashboard")

try:
    df = pd.read_csv("data/processed_sales.csv")

    sales_column = df.columns[-1]

    st.metric(
        "Total Sales",
        int(df[sales_column].sum())
    )

    st.metric(
        "Average Sales",
        round(df[sales_column].mean(), 2)
    )

    st.line_chart(df[sales_column])

    st.bar_chart(df[sales_column])

except:
    st.warning("Upload and preprocess data first.")