import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# -----------------------------------
# PAGE CONFIG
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
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    # -----------------------------------
    # READ DATA
    # -----------------------------------

    df = pd.read_csv(uploaded_file, encoding='latin1')

    # Convert date column if available
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'])

    # -----------------------------------
    # SIDEBAR FILTERS
    # -----------------------------------

    st.sidebar.header("📌 Filter Data")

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

    numeric_columns = df.select_dtypes(include='number').columns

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
    # DATA PREVIEW
    # -----------------------------------

    st.subheader("🗂 Dataset Preview")

    st.dataframe(df)

    # -----------------------------------
    # GRAPH SELECTION
    # -----------------------------------

    st.sidebar.header("📊 Graph Settings")

    graph_type = st.sidebar.selectbox(
        "Select Graph Type",
        [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot",
            "Histogram",
            "Pie Chart",
            "Box Plot",
            "Heatmap"
        ]
    )

    all_columns = df.columns.tolist()

    # -----------------------------------
    # BAR CHART
    # -----------------------------------

    if graph_type == "Bar Chart":

        x_axis = st.sidebar.selectbox("Select X-axis", all_columns)
        y_axis = st.sidebar.selectbox("Select Y-axis", numeric_columns)

        fig = px.bar(
            df,
            x=x_axis,
            y=y_axis,
            color=x_axis,
            title=f"{y_axis} by {x_axis}"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # LINE CHART
    # -----------------------------------

    elif graph_type == "Line Chart":

        x_axis = st.sidebar.selectbox("Select X-axis", all_columns)
        y_axis = st.sidebar.selectbox("Select Y-axis", numeric_columns)

        fig = px.line(
            df,
            x=x_axis,
            y=y_axis,
            markers=True,
            title=f"{y_axis} vs {x_axis}"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # SCATTER PLOT
    # -----------------------------------

    elif graph_type == "Scatter Plot":

        x_axis = st.sidebar.selectbox("Select X-axis", numeric_columns)
        y_axis = st.sidebar.selectbox("Select Y-axis", numeric_columns)

        fig = px.scatter(
            df,
            x=x_axis,
            y=y_axis,
            color=y_axis,
            size=y_axis,
            hover_data=all_columns,
            title=f"{y_axis} vs {x_axis}"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # HISTOGRAM
    # -----------------------------------

    elif graph_type == "Histogram":

        column = st.sidebar.selectbox(
            "Select Column",
            numeric_columns
        )

        fig = px.histogram(
            df,
            x=column,
            nbins=30,
            title=f"{column} Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # PIE CHART
    # -----------------------------------

    elif graph_type == "Pie Chart":

        category_col = st.sidebar.selectbox(
            "Select Category Column",
            all_columns
        )

        value_col = st.sidebar.selectbox(
            "Select Value Column",
            numeric_columns
        )

        pie_data = df.groupby(category_col)[value_col].sum().reset_index()

        fig = px.pie(
            pie_data,
            names=category_col,
            values=value_col,
            title=f"{value_col} Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # BOX PLOT
    # -----------------------------------

    elif graph_type == "Box Plot":

        y_axis = st.sidebar.selectbox(
            "Select Column",
            numeric_columns
        )

        fig = px.box(
            df,
            y=y_axis,
            title=f"{y_axis} Box Plot"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------------
    # HEATMAP
    # -----------------------------------

    elif graph_type == "Heatmap":

        st.subheader("🔥 Correlation Heatmap")

        corr = df[numeric_columns].corr()

        fig, ax = plt.subplots(figsize=(12, 6))

        sns.heatmap(
            corr,
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        st.pyplot(fig)

    # -----------------------------------
    # DOWNLOAD BUTTON
    # -----------------------------------

    st.subheader("⬇ Download Filtered Dataset")

    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="filtered_data.csv",
        mime="text/csv"
    )

else:

    st.info("📂 Please upload a CSV file to continue.")