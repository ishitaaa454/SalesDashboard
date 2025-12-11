import streamlit as st
import pandas as pd

from utils.data_loader import load_all_data
from utils.transformations import prepare_sales_fact, filter_data
from utils.kpis import (
    total_revenue,
    total_customers,
    top_n_customers,
    revenue_by_segment,
    revenue_by_city,
)
from utils.charts import (
    bar_top_customers,
    pie_revenue_segment,
    bar_revenue_city,
)
from utils.styling import apply_custom_css, section_header, info_badge


st.set_page_config(
    page_title="Customer Analysis - Sales Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="👥",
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

    segments = st.sidebar.multiselect(
        "Customer Segment",
        options=sorted(df["segment"].dropna().unique()),
        default=sorted(df["segment"].dropna().unique()),
    )

    categories = st.sidebar.multiselect(
        "Category",
        options=sorted(df["category"].dropna().unique()),
        default=sorted(df["category"].dropna().unique()),
    )

    return date_range, regions, segments, categories


def main():
    """Customer Analysis page."""
    df = get_data()

    # Power BI-style header
    st.markdown("""
    <div style="background-color: #FFFFFF; padding: 1.5rem; border: 1px solid #E1DFDD; border-radius: 2px; margin-bottom: 1.5rem; box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);">
        <h1 style="color: #323130; margin: 0; padding: 0; font-weight: 600; font-size: 1.75rem;">Customer Analysis</h1>
        <p style="color: #605E5C; margin-top: 0.5rem; font-size: 0.875rem; margin-bottom: 0;">Customer Segmentation & Performance Insights</p>
    </div>
    """, unsafe_allow_html=True)

    # Filters
    date_range, regions, segments, categories = sidebar_filters(df)

    filtered = filter_data(
        df,
        date_range=date_range,
        regions=regions,
        categories=categories,
        channels=None,
    )

    # Apply segment filter
    if segments:
        filtered = filtered[filtered["segment"].isin(segments)]

    # Info badge
    info_badge(f"Showing <strong>{len(filtered):,}</strong> records after filters applied", "#0078D4")

    # Customer KPIs
    section_header("Customer Performance Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric("Total Revenue", f"₹{total_revenue(filtered):,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        unique_customers = total_customers(filtered)
        st.metric("Unique Customers", f"{unique_customers}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        avg_customer_revenue = (
            total_revenue(filtered) / unique_customers if unique_customers > 0 else 0
        )
        st.metric("Avg Revenue per Customer", f"₹{avg_customer_revenue:,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        avg_orders_per_customer = (
            filtered["order_id"].nunique() / unique_customers
            if unique_customers > 0
            else 0
        )
        st.metric("Avg Orders per Customer", f"{avg_orders_per_customer:.1f}")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Revenue by Segment
    section_header("Revenue by Customer Segment")
    rev_segment = revenue_by_segment(filtered)
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(pie_revenue_segment(rev_segment), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col6:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown("**Revenue by Segment**", unsafe_allow_html=True)
        st.dataframe(rev_segment, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Top Customers
    section_header("Top Customers by Revenue")
    n_customers = st.slider("**Number of top customers to show:**", 5, 20, 10, key="customer_slider")
    top_cust = top_n_customers(filtered, n=n_customers)

    col7, col8 = st.columns(2)
    with col7:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown(f"**Top {n_customers} Customers**", unsafe_allow_html=True)
        st.dataframe(top_cust, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col8:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(bar_top_customers(top_cust), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Revenue by City
    section_header("Revenue by City")
    n_cities = st.slider("**Number of top cities to show:**", 5, 20, 10, key="city_slider")
    rev_city = revenue_by_city(filtered, n=n_cities)
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(bar_revenue_city(rev_city), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Customer Details Table
    section_header("Customer Details")
    customer_summary = (
        filtered.groupby(
            ["customer_id", "customer_name", "segment", "city", "country"]
        )
        .agg(
            {
                "line_total": "sum",
                "order_id": "nunique",
                "quantity": "sum",
            }
        )
        .reset_index()
        .rename(
            columns={
                "line_total": "Total Revenue",
                "order_id": "Order Count",
                "quantity": "Total Quantity",
            }
        )
        .sort_values("Total Revenue", ascending=False)
    )
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.dataframe(customer_summary, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()

