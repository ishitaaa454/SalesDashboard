import streamlit as st
import pandas as pd

from utils.data_loader import load_all_data
from utils.transformations import prepare_sales_fact, filter_data
from utils.kpis import (
    total_revenue,
    total_orders,
    revenue_by_region,
    revenue_by_channel,
    orders_by_region,
)
from utils.charts import (
    bar_revenue_region,
    bar_revenue_channel,
    bar_orders_region,
)
from utils.styling import apply_custom_css, section_header, info_badge


st.set_page_config(
    page_title="Region Analysis - Sales Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🌍",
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
    """Region Analysis page."""
    df = get_data()

    # Power BI-style header
    st.markdown("""
    <div style="background-color: #FFFFFF; padding: 1.5rem; border: 1px solid #E1DFDD; border-radius: 2px; margin-bottom: 1.5rem; box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);">
        <h1 style="color: #323130; margin: 0; padding: 0; font-weight: 600; font-size: 1.75rem;">Region Analysis</h1>
        <p style="color: #605E5C; margin-top: 0.5rem; font-size: 0.875rem; margin-bottom: 0;">Regional Performance & Channel Insights</p>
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

    # Region KPIs
    section_header("Regional Performance Metrics")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric("Total Revenue", f"₹{total_revenue(filtered):,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric("Total Orders", f"{total_orders(filtered):,}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        unique_regions = filtered["region"].nunique()
        st.metric("Active Regions", f"{unique_regions}")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Revenue by Region
    section_header("Revenue by Region")
    rev_region = revenue_by_region(filtered)
    col4, col5 = st.columns(2)
    
    with col4:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(bar_revenue_region(rev_region), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col5:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown("**Revenue by Region**", unsafe_allow_html=True)
        st.dataframe(rev_region, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Orders by Region
    section_header("Order Count by Region")
    orders_region = orders_by_region(filtered)
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(bar_orders_region(orders_region), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Revenue by Channel
    section_header("Revenue by Channel")
    rev_channel = revenue_by_channel(filtered)
    col6, col7 = st.columns(2)
    
    with col6:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(bar_revenue_channel(rev_channel), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col7:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown("**Revenue by Channel**", unsafe_allow_html=True)
        st.dataframe(rev_channel, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Regional Performance Table
    section_header("Regional Performance Summary")
    regional_summary = (
        filtered.groupby("region")
        .agg(
            {
                "line_total": "sum",
                "order_id": "nunique",
                "customer_id": "nunique",
                "quantity": "sum",
            }
        )
        .reset_index()
        .rename(
            columns={
                "line_total": "Total Revenue",
                "order_id": "Order Count",
                "customer_id": "Customer Count",
                "quantity": "Total Quantity",
            }
        )
        .sort_values("Total Revenue", ascending=False)
    )
    regional_summary["Avg Order Value"] = (
        regional_summary["Total Revenue"] / regional_summary["Order Count"]
    )
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.dataframe(regional_summary, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Channel Performance by Region
    section_header("Channel Performance by Region")
    channel_region = (
        filtered.groupby(["region", "channel"])["line_total"]
        .sum()
        .reset_index()
        .pivot(index="region", columns="channel", values="line_total")
        .fillna(0)
    )
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.dataframe(channel_region, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()

