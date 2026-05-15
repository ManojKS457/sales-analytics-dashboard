import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard Title
st.title("📊 Sales Analytics Dashboard")
st.markdown("Interactive Dashboard using Streamlit")

# Load Dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding='latin1')

# Convert Date Column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Sidebar
st.sidebar.header("Filter Options")

# Region Filter
region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

# Category Filter
category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Filter Data
filtered_df = df[
    (df['Region'].isin(region)) &
    (df['Category'].isin(category))
]

# KPI Section
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df.shape[0]

st.subheader("📌 Dashboard Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", total_orders)

# Sales by Region
st.subheader("📍 Sales by Region")

sales_region = filtered_df.groupby('Region')['Sales'].sum().reset_index()

fig1 = px.bar(
    sales_region,
    x='Region',
    y='Sales',
    color='Region',
    title='Region-wise Sales'
)

st.plotly_chart(fig1, use_container_width=True)

# Profit by Category
st.subheader("📦 Profit by Category")

profit_category = filtered_df.groupby('Category')['Profit'].sum().reset_index()

fig2 = px.pie(
    profit_category,
    names='Category',
    values='Profit',
    title='Profit Distribution'
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly Sales Trend
st.subheader("📈 Monthly Sales Trend")

filtered_df['Month'] = filtered_df['Order Date'].dt.to_period('M').astype(str)

monthly_sales = filtered_df.groupby('Month')['Sales'].sum().reset_index()

fig3 = px.line(
    monthly_sales,
    x='Month',
    y='Sales',
    markers=True,
    title='Monthly Sales'
)

st.plotly_chart(fig3, use_container_width=True)

# Scatter Plot
st.subheader("🎯 Discount vs Profit")

fig4 = px.scatter(
    filtered_df,
    x='Discount',
    y='Profit',
    color='Category',
    size='Sales',
    hover_data=['Sub-Category'],
    title='Discount Impact on Profit'
)

st.plotly_chart(fig4, use_container_width=True)

# Histogram
st.subheader("📊 Sales Distribution")

fig5 = px.histogram(
    filtered_df,
    x='Sales',
    nbins=30,
    title='Sales Distribution'
)

st.plotly_chart(fig5, use_container_width=True)

# Correlation Heatmap
st.subheader("🔥 Correlation Heatmap")

numeric_df = filtered_df.select_dtypes(include=['float64', 'int64'])

corr = numeric_df.corr()

fig, ax = plt.subplots(figsize=(10, 5))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    ax=ax
)

st.pyplot(fig)

# Data Preview
st.subheader("🗂 Dataset Preview")

st.dataframe(filtered_df)

# Download Filtered Data
csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name='filtered_sales_data.csv',
    mime='text/csv'
)