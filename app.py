import os
import streamlit as st
import pandas as pd

from utils.data_loader import load_all_data
from utils.transformations import prepare_sales_fact, filter_data
from utils.kpis import (
    total_revenue,
    total_orders,
    total_customers,
    average_order_value,
    revenue_by_month,
    revenue_by_category,
    top_n_customers,
)
from utils.charts import (
    line_revenue_month,
    bar_revenue_category,
    bar_top_customers,
)
from utils.styling import apply_custom_css, section_header, info_badge


st.set_page_config(
    page_title="Sales Analytics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="📊",
)

# Apply custom CSS
apply_custom_css()


@st.cache_data
def get_data():
    """Load and prepare all data with caching for performance."""
    orders, customers, products = load_all_data()
    fact = prepare_sales_fact(orders, customers, products)
    return fact


def sidebar_filters(df: pd.DataFrame):
    """Create Power BI-style sidebar filters."""
    st.sidebar.markdown("### **Filters**")
    st.sidebar.markdown("---")

    min_date = df["order_date"].min()
    max_date = df["order_date"].max()

    date_range = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    regions = st.sidebar.multiselect(
        "Region",
        options=sorted(df["region"].dropna().unique()),
        default=sorted(df["region"].dropna().unique()),
    )

    categories = st.sidebar.multiselect(
        "Category",
        options=sorted(df["category"].dropna().unique()),
        default=sorted(df["category"].dropna().unique()),
    )

    channels = st.sidebar.multiselect(
        "Channel",
        options=sorted(df["channel"].dropna().unique()),
        default=sorted(df["channel"].dropna().unique()),
    )

    return date_range, regions, categories, channels


def main():
    """Main dashboard page - Overview."""
    df = get_data()

    # Power BI-style header
    st.markdown("""
    <div style="background-color: #FFFFFF; padding: 1.5rem; border: 1px solid #E1DFDD; border-radius: 2px; margin-bottom: 1.5rem; box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);">
        <h1 style="color: #323130; margin: 0; padding: 0; font-weight: 600; font-size: 1.75rem;">Sales Analytics Dashboard</h1>
        <p style="color: #605E5C; margin-top: 0.5rem; font-size: 0.875rem; margin-bottom: 0;">Real-time Business Intelligence & Analytics</p>
    </div>
    """, unsafe_allow_html=True)

    # Filters
    date_range, regions, categories, channels = sidebar_filters(df)

    filtered = filter_data(
        df,
        date_range=date_range,
        regions=regions,
        categories=categories,
        channels=channels,
    )

    # Info badge
    info_badge(f"Showing <strong>{len(filtered):,}</strong> records after filters applied", "#0078D4")

    # KPIs with Power BI-style tiles
    section_header("Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric(
            label="Total Revenue",
            value=f"₹{total_revenue(filtered):,.0f}",
            help="Sum of all order line totals"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric(
            label="Total Orders",
            value=f"{total_orders(filtered):,}",
            help="Number of unique orders"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric(
            label="Unique Customers",
            value=f"{total_customers(filtered):,}",
            help="Number of distinct customers"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric(
            label="Avg Order Value",
            value=f"₹{average_order_value(filtered):,.0f}",
            help="Average revenue per order"
        )
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts row 1
    section_header("Revenue Analysis")
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        rev_month = revenue_by_month(filtered)
        st.plotly_chart(line_revenue_month(rev_month), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col6:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        rev_cat = revenue_by_category(filtered)
        st.plotly_chart(bar_revenue_category(rev_cat), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Charts row 2 - top customers table + bar
    section_header("Top Customers")
    top_cust = top_n_customers(filtered, n=10)

    col7, col8 = st.columns(2)
    with col7:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown("**Top 10 Customers by Revenue**", unsafe_allow_html=True)
        st.dataframe(top_cust, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col8:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(bar_top_customers(top_cust), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
