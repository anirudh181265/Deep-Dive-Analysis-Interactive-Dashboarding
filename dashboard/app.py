import os
import sys
import streamlit as st
import pandas as pd
import datetime

# Add project root to path to allow importing src modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_cleaning import load_data, clean_data
from src.kpi import calculate_kpis
from src.visualization import (
    plot_sales_by_category,
    plot_sales_by_region,
    plot_monthly_sales_trend,
    plot_correlation_heatmap
)

# ----------------- PAGE CONFIGURATION -----------------
st.set_page_config(
    page_title="Deep-Dive Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS Styling
st.markdown("""
    <style>
    /* Main Layout Styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Title Banner */
    .title-banner {
        background: linear-gradient(135deg, #1f4068, #162447);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .title-banner h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
        color: #e4e4e4;
    }
    .title-banner p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        color: #b0c4de;
    }
    
    /* KPI Metric Cards styling */
    .kpi-card {
        background-color: #f8f9fa;
        border-left: 5px solid #1f4068;
        padding: 1.25rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        text-align: center;
    }
    .kpi-title {
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #6c757d;
        margin-bottom: 0.25rem;
    }
    .kpi-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #162447;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #1f4068;
        border-bottom: 2px solid #e4e4e4;
        padding-bottom: 0.5rem;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------- DATA LOADING -----------------
@st.cache_data
def get_cleaned_data():
    raw_data_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "sales_data.csv")
    df = load_data(raw_data_path)
    return clean_data(df)

df = get_cleaned_data()

if df is None:
    st.error("Could not load data! Please make sure 'data/sales_data.csv' exists.")
    st.stop()

# ----------------- SIDEBAR FILTERS -----------------
st.sidebar.image("https://img.icons8.com/clouds/150/000000/presentation.png", width=120)
st.sidebar.title("Dashboard Filters")
st.sidebar.markdown("Use filters below to customize the views.")

# Filter by Date Range
min_date = df['Order Date'].min().date()
max_date = df['Order Date'].max().date()

start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=[min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Filter by Region
all_regions = sorted(df['Region'].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Select Regions",
    options=all_regions,
    default=all_regions
)

# Filter by Segment
all_segments = sorted(df['Segment'].unique().tolist())
selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    options=all_segments,
    default=all_segments
)

# Apply filters
filtered_df = df[
    (df['Order Date'].dt.date >= start_date) &
    (df['Order Date'].dt.date <= end_date) &
    (df['Region'].isin(selected_regions)) &
    (df['Segment'].isin(selected_segments))
]

# ----------------- HEADER -----------------
st.markdown("""
    <div class="title-banner">
        <h1>Interactive Sales Performance Dashboard</h1>
        <p>Deep-Dive Analysis & Visualizations | Internship Project Submission</p>
    </div>
""", unsafe_allow_html=True)

# ----------------- KPI CARDS -----------------
kpis = calculate_kpis(filtered_df)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Sales</div>
            <div class="kpi-value">${kpis['total_sales']:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Profit</div>
            <div class="kpi-value">${kpis['total_profit']:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Orders</div>
            <div class="kpi-value">{kpis['total_orders']:,}</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Sales / Order</div>
            <div class="kpi-value">${kpis['average_sales']:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Customers</div>
            <div class="kpi-value">{kpis['total_customers']:,}</div>
        </div>
    """, unsafe_allow_html=True)

# ----------------- VISUALIZATIONS SECTION -----------------
st.markdown('<div class="section-header">Visual Trend & Distribution Analysis</div>', unsafe_allow_html=True)

# Row 1: Line Chart & Pie Chart
row1_col1, row1_col2 = st.columns([3, 2])

with row1_col1:
    st.subheader("Monthly Sales Trend")
    if not filtered_df.empty:
        fig_trend = plot_monthly_sales_trend(filtered_df)
        st.pyplot(fig_trend)
    else:
        st.info("No data available for the selected filters.")

with row1_col2:
    st.subheader("Sales Distribution by Region")
    if not filtered_df.empty:
        fig_region = plot_sales_by_region(filtered_df)
        st.pyplot(fig_region)
    else:
        st.info("No data available for the selected filters.")

# Row 2: Category Sales & Heatmap
st.markdown('<div class="section-header">Product & Correlation Analysis</div>', unsafe_allow_html=True)
row2_col1, row2_col2 = st.columns([3, 2])

with row2_col1:
    st.subheader("Sales by Product Category")
    if not filtered_df.empty:
        fig_cat = plot_sales_by_category(filtered_df)
        st.pyplot(fig_cat)
    else:
        st.info("No data available for the selected filters.")

with row2_col2:
    st.subheader("Key Metrics Correlation")
    if not filtered_df.empty:
        fig_heat = plot_correlation_heatmap(filtered_df)
        st.pyplot(fig_heat)
    else:
        st.info("No data available for the selected filters.")

# Row 3: Top Products & Raw Data Explorer
st.markdown('<div class="section-header">Top Performing Products & Raw Data Explorer</div>', unsafe_allow_html=True)
row3_col1, row3_col2 = st.columns([1, 1])

with row3_col1:
    st.subheader("Top 10 Products by Sales")
    if not filtered_df.empty:
        top_products = (
            filtered_df.groupby('Product Name')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
            .head(10)
        )
        st.dataframe(
            top_products.style.format({'Sales': '${:,.2f}'}),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No data available.")

with row3_col2:
    st.subheader("Data Explorer")
    if not filtered_df.empty:
        st.dataframe(filtered_df.head(100), use_container_width=True)
        # Download button
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Cleaned Filtered Data as CSV",
            data=csv,
            file_name='filtered_sales_data.csv',
            mime='text/csv',
        )
    else:
        st.info("No data available.")
        
# ----------------- FOOTER -----------------
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #6c757d; font-size: 0.85rem;'>"
    "Deep-Dive Sales Dashboard Project | Created by Anirudh Varanasi | © 2026"
    "</div>",
    unsafe_allow_html=True
)
