import streamlit as st
import pandas as pd

st.title("📂 Data Upload")

uploaded_file = st.file_uploader(
    "Upload Sales CSV File",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.success("File Uploaded Successfully")

    st.dataframe(df)

    df.to_csv("data/sales.csv", index=False)