import streamlit as st
import pandas as pd

st.title("📊 Exploratory Data Analysis")

try:
    df = pd.read_csv("data/processed_sales.csv")

    st.write(df.describe())

    sales_column = df.columns[-1]

    st.line_chart(df[sales_column])

except:
    st.warning("Processed data not found.")