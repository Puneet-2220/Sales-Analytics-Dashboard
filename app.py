import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Sales Analytics Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_sample_data():
    np.random.seed(42)
    dates = pd.date_range(start="2025-01-01", end="2026-12-25", freq="D")
    regions = ["North", "South", "East", "West"]
    categories = {
        "Technology": ["Laptop", "Smartphone", "Headphones", "Monitor"],
        "Furniture": ["Office Chair", "Study Desk", "Bookshelf", "Sofa"],
        "Office Supplies": ["Printer Paper", "Notebooks", "Binders", "Pens"]
    }
    
    rows = []
    for _ in range(1200):
        date = np.random.choice(dates)
        region = np.random.choice(regions)
        cat = np.random.choice(list(categories.keys()))
        sub_cat = np.random.choice(categories[cat])
        sales = round(np.random.uniform(500, 15000), 2)
        discount = np.random.choice([0, 0.05, 0.1, 0.2, 0.3], p=[0.4, 0.2, 0.2, 0.15, 0.05])
        margin = np.random.uniform(0.08, 0.35) - (discount * 0.5)
        profit = round(sales * margin, 2)
        qty = np.random.randint(1, 8)
        rows.append([date, region, cat, sub_cat, sales, profit, discount, qty])
        
    df = pd.DataFrame(rows, columns=["Order Date", "Region", "Category", "Product", "Sales", "Profit", "Discount", "Quantity"])
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df

df = load_sample_data()

# Sidebar Filters
st.sidebar.header("🔍 Filter Data")
region_filter = st.sidebar.multiselect("Select Region", options=df["Region"].unique(), default=df["Region"].unique())
category_filter = st.sidebar.multiselect("Select Category", options=df["Category"].unique(), default=df["Category"].unique())

filtered_df = df[(df["Region"].isin(region_filter)) & (df["Category"].isin(category_filter))]

# Title
st.title("📊 E-Commerce Sales & Profit Analytics Dashboard")
st.markdown("Interactive business dashboard to track **Revenue, Profit Margins, Regional Performance**, and **Category Trends**.")

# Top KPI Cards
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
total_orders = len(filtered_df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Profit Margin", f"{profit_margin:.1f}%")
col4.metric("Total Orders", f"{total_orders:,}")

st.divider()

# Row 1 Charts
c1, c2 = st.columns(2)

with c1:
    monthly_sales = filtered_df.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
    fig_trend = px.line(monthly_sales, x="Month", y=["Sales", "Profit"], title="📈 Monthly Sales vs Profit Trend", markers=True)
    st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    cat_sales = filtered_df.groupby("Category")[["Sales", "Profit"]].sum().reset_index()
    fig_cat = px.bar(cat_sales, x="Category", y=["Sales", "Profit"], barmode="group", title="🏷️ Sales & Profit by Category")
    st.plotly_chart(fig_cat, use_container_width=True)

# Row 2 Charts
c3, c4 = st.columns(2)

with c3:
    reg_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()
    fig_reg = px.pie(reg_sales, values="Sales", names="Region", hole=0.4, title="🌍 Regional Sales Share")
    st.plotly_chart(fig_reg, use_container_width=True)

with c4:
    top_products = filtered_df.groupby("Product")["Profit"].sum().sort_values(ascending=True).reset_index()
    fig_prod = px.bar(top_products, x="Profit", y="Product", orientation="h", title="🏆 Total Profit by Product")
    st.plotly_chart(fig_prod, use_container_width=True)

# Quick Insight Box
loss_orders = filtered_df[filtered_df["Profit"] < 0]
if len(loss_orders) > 0:
    st.warning(f"💡 **Business Insight:** There are **{len(loss_orders)} orders** currently generating negative profit (mostly tied to high discounts of 20%–30%).")
else:
    st.success("💡 **Business Insight:** All filtered orders are currently profitable!")
