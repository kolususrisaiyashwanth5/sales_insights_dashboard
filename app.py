import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set Streamlit page config
st.set_page_config(page_title="📊 Sales Insights Dashboard", layout="wide")

st.title("📊 Sales Insights Dashboard")
st.markdown("Analyze sales performance, revenue trends, and regional insights.")

# ---- Sample Sales Dataset ----
@st.cache_data
def load_data():
    np.random.seed(42)
    data = {
        "OrderID": range(1, 201),
        "Product": np.random.choice(["Laptop", "Phone", "Tablet", "Headphones", "Monitor"], 200),
        "Region": np.random.choice(["North", "South", "East", "West"], 200),
        "Sales": np.random.randint(200, 2000, 200),
        "Quantity": np.random.randint(1, 5, 200),
        "Month": np.random.choice(
            ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 200
        )
    }
    return pd.DataFrame(data)

df = load_data()

# ---- Sidebar filters ----
st.sidebar.header("🔎 Filters")
region = st.sidebar.multiselect("Select Region(s):", df["Region"].unique(), default=df["Region"].unique())
product = st.sidebar.multiselect("Select Product(s):", df["Product"].unique(), default=df["Product"].unique())

filtered_df = df[(df["Region"].isin(region)) & (df["Product"].isin(product))]

# ---- KPI Metrics ----
st.subheader("📌 Key Metrics")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Revenue", f"${filtered_df['Sales'].sum():,}")
with col2:
    st.metric("Total Quantity Sold", f"{filtered_df['Quantity'].sum():,}")
with col3:
    st.metric("Average Order Value", f"${filtered_df['Sales'].mean():.2f}")

# ---- Charts ----
st.subheader("📊 Visual Insights")

tab1, tab2, tab3 = st.tabs(["Revenue by Region", "Top Products", "Monthly Trends"])

with tab1:
    st.markdown("### Revenue by Region")
    region_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()
    fig, ax = plt.subplots()
    sns.barplot(x="Region", y="Sales", data=region_sales, ax=ax, palette="viridis")
    st.pyplot(fig)

with tab2:
    st.markdown("### Top 5 Products by Revenue")
    product_sales = filtered_df.groupby("Product")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False).head(5)
    fig, ax = plt.subplots()
    sns.barplot(x="Sales", y="Product", data=product_sales, ax=ax, palette="magma")
    st.pyplot(fig)

with tab3:
    st.markdown("### Monthly Sales Trend")
    monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reindex(
        ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    )
    fig, ax = plt.subplots()
    monthly_sales.plot(kind="line", marker="o", ax=ax, color="blue")
    plt.xticks(rotation=45)
    st.pyplot(fig)

# ---- Data Table ----
st.subheader("📑 Raw Data")
st.dataframe(filtered_df)
