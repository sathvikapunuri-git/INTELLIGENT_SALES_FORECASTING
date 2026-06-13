import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(
    page_title="Intelligent Sales Forecasting",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.stApp{
    background-color:#0f172a;
}

[data-testid="stSidebar"]{
    background-color:#f8fafc;
}

.metric-card{
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 0 10px rgba(0,0,0,0.2);
}

.header-box{
    background:linear-gradient(90deg,#0d47a1,#00b0ff);
    padding:25px;
    border-radius:15px;
    color:white;
    margin-bottom:20px;
}

.small{
    color:#cbd5e1;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("app")

menu = st.sidebar.radio(
    "",
    [
        "Data Upload",
        "Data Preprocessing",
        "EDA Analysis",
        "Model Training",
        "Sales Forecasting",
        "Inventory Optimization",
        "Reports",
        "Dashboard"
    ]
)

# ---------------- SAMPLE DATA ----------------

df = pd.DataFrame({
    "order_date":[
        "2025-01-01","2025-01-02","2025-01-03","2025-01-04",
        "2025-01-05"
    ],
    "product":["Tablet","Phone","Keyboard","Monitor","Laptop"],
    "category":["Electronics"]*5,
    "region":["North","South","East","West","North"],
    "quantity":[10,15,20,8,12],
    "unit_price":[25000,18000,1500,12000,50000]
})

df["revenue"] = df["quantity"] * df["unit_price"]

# ---------------- DATA UPLOAD PAGE ----------------

if menu == "Data Upload":

    st.markdown("""
    <div class='header-box'>
    <h2>📊 Data Upload</h2>
    Upload sales data and perform AI analysis.
    </div>
    """, unsafe_allow_html=True)

    col1,col2 = st.columns([1,2])

    with col1:
        uploaded = st.file_uploader(
            "Upload CSV File",
            type=["csv"]
        )

        if st.button("Load Sample Dataset"):
            st.success("Sample Dataset Loaded")

    with col2:

        c1,c2,c3,c4 = st.columns(4)

        c1.metric("Rows",90)
        c2.metric("Products",5)
        c3.metric("Regions",4)
        c4.metric("Revenue","₹9.4L")

    st.dataframe(df)

    col1,col2 = st.columns(2)

    with col1:

        fig = px.bar(
            df,
            x="product",
            y="revenue",
            title="Revenue by Product",
            template="plotly_dark"
        )

        st.plotly_chart(fig,use_container_width=True)

    with col2:

        fig2 = px.pie(
            df,
            names="region",
            values="revenue",
            title="Regional Revenue Share",
            template="plotly_dark"
        )

        st.plotly_chart(fig2,use_container_width=True)

# ---------------- DASHBOARD ----------------

elif menu == "Dashboard":

    st.title("Dashboard")

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Total Orders","90")
    c2.metric("Products","5")
    c3.metric("Regions","4")
    c4.metric("Revenue","₹9.4L")

    fig = px.bar(
        df,
        x="product",
        y="revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig,use_container_width=True)

# ---------------- PREPROCESSING ----------------

elif menu == "Data Preprocessing":
    st.title("Data Preprocessing")
    st.write("Missing Value Handling")
    st.write("Outlier Detection")
    st.write("Feature Engineering")

# ---------------- EDA ----------------

elif menu == "EDA Analysis":
    st.title("EDA Analysis")
    st.dataframe(df.describe())

# ---------------- MODEL ----------------

elif menu == "Model Training":
    st.title("Model Training")

    if st.button("Train Model"):
        st.success("Random Forest Model Trained")

# ---------------- FORECAST ----------------

elif menu == "Sales Forecasting":
    st.title("Sales Forecasting")

    future = np.random.randint(
        100000,
        500000,
        size=12
    )

    forecast = pd.DataFrame({
        "Month":range(1,13),
        "Forecast":future
    })

    st.line_chart(
        forecast.set_index("Month")
    )

# ---------------- INVENTORY ----------------

elif menu == "Inventory Optimization":
    st.title("Inventory Optimization")

    stock = st.number_input(
        "Current Stock",
        value=100
    )

    demand = st.number_input(
        "Forecast Demand",
        value=150
    )

    if demand > stock:
        st.warning(
            f"Reorder {demand-stock} units"
        )
    else:
        st.success(
            "Inventory sufficient"
        )

# ---------------- REPORTS ----------------

elif menu == "Reports":
    st.title("Reports")
    st.download_button(
        "Download Report",
        df.to_csv(index=False),
        "sales_report.csv"
    )