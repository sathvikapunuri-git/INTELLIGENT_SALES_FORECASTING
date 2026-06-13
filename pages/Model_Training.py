import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

st.title("🤖 Model Training")

if st.button("Train Model"):

    df = pd.read_csv("data/processed_sales.csv")

    df["Day"] = range(1, len(df)+1)

    X = df[["Day"]]

    sales_column = df.columns[-2]

    y = df[sales_column]

    model = LinearRegression()

    model.fit(X, y)

    joblib.dump(model, "models/sales_model.pkl")

    st.success("Model Trained Successfully")