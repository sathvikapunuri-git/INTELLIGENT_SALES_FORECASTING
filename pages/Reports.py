import streamlit as st
import pandas as pd

st.title("📑 Reports")

try:
    df = pd.read_csv("data/processed_sales.csv")

    st.dataframe(df)

    csv = df.to_csv(index=False)

    st.download_button(
        "Download Report",
        csv,
        "sales_report.csv",
        "text/csv"
    )

except:
    st.warning("No report available.")