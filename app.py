import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Coffee Sales Dashboard",
    page_icon="☕",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_excel("Afficionado Coffee Roasters.xlsx")
    df.columns = df.columns.str.strip()
    return df

df = load_data()

df["revenue"] = df["transaction_qty"] * df["unit_price"]

st.title("☕ Afficionado Coffee Roasters Dashboard")
st.markdown("Sales Performance Analysis Dashboard")

st.sidebar.header("Filters")

if "store_location" in df.columns:
    store = st.sidebar.multiselect(
        "Select Store",
        options=df["store_location"].unique(),
        default=df["store_location"].unique()
    )

    df = df[df["store_location"].isin(store)]

total_revenue = df["revenue"].sum()
total_transactions = df["transaction_id"].nunique()
total_quantity = df["transaction_qty"].sum()
average_order_value = total_revenue / total_transactions

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Transactions", f"{total_transactions:,}")
col3.metric("Products Sold", f"{total_quantity:,}")
col4.metric("Average Order Value", f"${average_order_value:,.2f}")

st.divider()

if "store_location" in df.columns:
    revenue_by_store = df.groupby("store_location")["revenue"].sum().reset_index()

    fig_store = px.bar(
        revenue_by_store,
        x="store_location",
        y="revenue",
        title="Revenue by Store Location"
    )

    st.plotly_chart(fig_store, use_container_width=True)

if "product_category" in df.columns:
    revenue_by_category = df.groupby("product_category")["revenue"].sum().reset_index()

    fig_category = px.pie(
        revenue_by_category,
        names="product_category",
        values="revenue",
        title="Revenue by Product Category"
    )

    st.plotly_chart(fig_category, use_container_width=True)

if "product_type" in df.columns:
    top_products = (
        df.groupby("product_type")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_products = px.bar(
        top_products,
        x="revenue",
        y="product_type",
        orientation="h",
        title="Top 10 Product Types by Revenue"
    )

    st.plotly_chart(fig_products, use_container_width=True)

st.subheader("Dataset Preview")
st.dataframe(df, use_container_width=True)
