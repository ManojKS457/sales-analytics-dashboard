import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------------
# LOAD CSS
# -----------------------------------

def load_css():
    with open("styles/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -----------------------------------
# TITLE
# -----------------------------------

st.title("📊 Sales Analytics Dashboard")
st.markdown("### Interactive Dashboard using Streamlit")

# -----------------------------------
# FILE UPLOADER
# -----------------------------------

uploaded_file = st.file_uploader(
    "📂 Upload CSV File",
    type=["csv"]
)

# -----------------------------------
# IF FILE IS UPLOADED
# -----------------------------------

if uploaded_file is not None:

    # Read CSV File
    df = pd.read_csv(uploaded_file, encoding='latin1')

    # Convert Date Column
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'])

    # -----------------------------------
    # SIDEBAR FILTERS
    # -----------------------------------

    st.sidebar.header("📌 Filter Options")

    # Region Filter
    if 'Region' in df.columns:

        region = st.sidebar.multiselect(
            "Select Region",
            options=df['Region'].unique(),
            default=df['Region'].unique()
        )

        df = df[df['Region'].isin(region)]

    # Category Filter
    if 'Category' in df.columns:

        category = st.sidebar.multiselect(
            "Select Category",
            options=df['Category'].unique(),
            default=df['Category'].unique()
        )

        df = df[df['Category'].isin(category)]

    # -----------------------------------
    # KPI METRICS
    # -----------------------------------

    st.subheader("📈 Dashboard Metrics")

    total_rows = df.shape[0]
    total_columns = df.shape[1]

    if 'Sales' in df.columns:
        total_sales = df['Sales'].sum()
    else:
        total_sales = 0

    if 'Profit' in df.columns:
        total_profit = df['Profit'].sum()
    else:
        total_profit = 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Rows", total_rows)
    col2.metric("Columns", total_columns)
    col3.metric("Total Sales", f"${total_sales:,.2f}")
    col4.metric("Total Profit", f"${total_profit:,.2f}")

    # -----------------------------------
    # DATASET PREVIEW
    # -----------------------------------

    st.subheader("🗂 Dataset Preview")

    st.dataframe(df)

    # -----------------------------------
    # DASHBOARD VISUALIZATIONS
    # -----------------------------------

    st.subheader("📊 Dashboard Visualizations")

    # ================================
    # BAR CHART
    # ================================

    if 'Region' in df.columns and 'Sales' in df.columns:

        st.subheader("📍 Sales by Region")

        sales_region = df.groupby('Region')['Sales'].sum().reset_index()

        fig1 = px.bar(
            sales_region,
            x='Region',
            y='Sales',
            color='Region',
            title='Region-wise Sales'
        )

        st.plotly_chart(fig1, use_container_width=True)

    # ================================
    # PIE CHART
    # ================================

    if 'Category' in df.columns and 'Profit' in df.columns:

        st.subheader("🥧 Profit by Category")

        profit_category = df.groupby('Category')['Profit'].sum().reset_index()

        fig2 = px.pie(
            profit_category,
            names='Category',
            values='Profit',
            title='Profit Distribution'
        )

        st.plotly_chart(fig2, use_container_width=True)

    # ================================
    # LINE CHART
    # ================================

    if 'Order Date' in df.columns and 'Sales' in df.columns:

        st.subheader("📈 Monthly Sales Trend")

        df['Month'] = df['Order Date'].dt.to_period('M').astype(str)

        monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()

        fig3 = px.line(
            monthly_sales,
            x='Month',
            y='Sales',
            markers=True,
            title='Monthly Sales Trend'
        )

        st.plotly_chart(fig3, use_container_width=True)

    # ================================
    # SCATTER PLOT
    # ================================

    if (
        'Discount' in df.columns and
        'Profit' in df.columns and
        'Sales' in df.columns
    ):

        st.subheader("🎯 Discount vs Profit")

        fig4 = px.scatter(
            df,
            x='Discount',
            y='Profit',
            color='Category',
            size='Sales',
            hover_data=['Sub-Category'],
            title='Discount Impact on Profit'
        )

        st.plotly_chart(fig4, use_container_width=True)

    # ================================
    # HISTOGRAM
    # ================================

    if 'Sales' in df.columns:

        st.subheader("📊 Sales Distribution")

        fig5 = px.histogram(
            df,
            x='Sales',
            nbins=30,
            title='Sales Distribution'
        )

        st.plotly_chart(fig5, use_container_width=True)

    # ================================
    # BOX PLOT
    # ================================

    if 'Profit' in df.columns:

        st.subheader("📦 Profit Box Plot")

        fig6 = px.box(
            df,
            y='Profit',
            title='Profit Distribution'
        )

        st.plotly_chart(fig6, use_container_width=True)

    # ================================
    # HEATMAP
    # ================================

    st.subheader("🔥 Correlation Heatmap")

    numeric_df = df.select_dtypes(include=['float64', 'int64'])

    corr = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm',
        ax=ax
    )

    st.pyplot(fig)

    # -----------------------------------
    # DOWNLOAD FILTERED DATA
    # -----------------------------------

    st.subheader("⬇ Download Filtered Dataset")

    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="filtered_data.csv",
        mime="text/csv"
    )

# -----------------------------------
# IF NO FILE UPLOADED
# -----------------------------------

else:

    st.info("📂 Please upload a CSV file to continue.")