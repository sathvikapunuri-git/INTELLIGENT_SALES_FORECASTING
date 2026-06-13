import streamlit as st
import pandas as pd

st.title("🧹 Data Preprocessing")

try:
    df = pd.read_csv("data/sales.csv")

    st.subheader("Original Data")
    st.dataframe(df)

    df = df.dropna()

    st.subheader("Processed Data")
    st.dataframe(df)

    df.to_csv("data/processed_sales.csv", index=False)

except:
    st.warning("Upload data first.")