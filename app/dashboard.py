import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="AI Sales Forecasting Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main App */
.main {
    padding-top: 1rem;
}

/* KPI Cards */
div[data-testid="metric-container"] {
    background-color: #262730;
    border: 1px solid #00C8FF;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 0px 8px rgba(0,200,255,0.2);
}

/* Title */
h1 {
    color: #00C8FF;
}

/* Hide Streamlit Branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD DATA
# ==================================================

df = pd.read_csv("data/superstore.csv")

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("📊 Dashboard Controls")

st.sidebar.markdown(
    "Filter data and explore business performance."
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + sorted(df["Region"].unique())
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(df["Category"].unique())
)

# ==================================================
# FILTER DATA
# ==================================================

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# ==================================================
# HEADER
# ==================================================

st.title("📊 AI Sales Forecasting Dashboard")
st.caption(
    "Real-Time Business Intelligence & Sales Prediction"
)

st.markdown("---")

# ==================================================
# KPI SECTION
# ==================================================

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = len(filtered_df)

st.subheader("📈 Business Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.0f}"
    )

with col2:
    st.metric(
        "📦 Total Orders",
        f"{total_orders:,}"
    )

with col3:
    st.metric(
        "📈 Total Profit",
        f"${total_profit:,.0f}"
    )

# ==================================================
# EXTRA STATS
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        f"Regions: {filtered_df['Region'].nunique()}"
    )

with col2:
    st.info(
        f"Categories: {filtered_df['Category'].nunique()}"
    )

with col3:
    st.info(
        f"Products: {filtered_df['Product Name'].nunique()}"
    )

# ==================================================
# DATA PREVIEW
# ==================================================

st.subheader("📋 Dataset Preview")

st.dataframe(
    filtered_df.head(),
    use_container_width=True
)

# ==================================================
# SALES BY REGION
# ==================================================

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

fig_region = px.bar(
    x=region_sales.index,
    y=region_sales.values,
    title="Sales by Region",
    labels={"x": "Region", "y": "Sales"}
)

fig_region.update_layout(
    template="plotly_dark",
    height=450
)

# ==================================================
# SALES BY CATEGORY
# ==================================================

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

fig_category = px.bar(
    x=category_sales.index,
    y=category_sales.values,
    title="Sales by Category",
    labels={"x": "Category", "y": "Sales"}
)

fig_category.update_layout(
    template="plotly_dark",
    height=450
)

# ==================================================
# CHARTS ROW
# ==================================================

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        fig_region,
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

# ==================================================
# MONTHLY SALES TREND
# ==================================================

st.subheader("📈 Monthly Sales Trend")

trend_df = filtered_df.copy()

trend_df["Order Date"] = pd.to_datetime(
    trend_df["Order Date"]
)

monthly_sales = (
    trend_df.groupby(
        pd.Grouper(
            key="Order Date",
            freq="ME"
        )
    )["Sales"]
    .sum()
    .reset_index()
)

fig_trend = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)

fig_trend.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)

# ==================================================
# TOP PRODUCTS
# ==================================================

st.subheader("🏆 Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales"
)

fig_products.update_layout(
    template="plotly_dark",
    height=600,
    yaxis=dict(autorange="reversed")
)

st.plotly_chart(
    fig_products,
    use_container_width=True
)

# ==================================================
# AI FORECAST
# ==================================================

st.markdown("---")

st.header("🤖 AI Sales Forecast")

if st.button("🚀 Predict Next Month Sales"):

    forecast_df = filtered_df.copy()

    forecast_df["Order Date"] = pd.to_datetime(
        forecast_df["Order Date"]
    )

    monthly_forecast = (
        forecast_df.groupby(
            pd.Grouper(
                key="Order Date",
                freq="ME"
            )
        )["Sales"]
        .sum()
        .reset_index()
    )

    monthly_forecast["Month_Number"] = range(
        1,
        len(monthly_forecast) + 1
    )

    X = monthly_forecast[["Month_Number"]]
    y = monthly_forecast["Sales"]

    model = LinearRegression()
    model.fit(X, y)

    next_month = len(monthly_forecast) + 1

    prediction = model.predict(
        pd.DataFrame(
            {"Month_Number": [next_month]}
        )
    )

    st.metric(
        "📅 Forecasted Next Month Sales",
        f"${prediction[0]:,.2f}"
    )
