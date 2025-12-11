import streamlit as st
import pandas as pd

from utils.data_loader import load_all_data
from utils.transformations import prepare_sales_fact, filter_data
from utils.kpis import (
    total_revenue,
    revenue_by_category,
    revenue_by_subcategory,
    top_n_products,
)
from utils.charts import (
    bar_revenue_category,
    bar_revenue_subcategory,
    bar_top_products,
    scatter_quantity_revenue,
)
from utils.styling import apply_custom_css, section_header, info_badge


st.set_page_config(
    page_title="Product Analysis - Sales Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="📦",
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
    """Product Analysis page."""
    df = get_data()

    # Power BI-style header
    st.markdown("""
    <div style="background-color: #FFFFFF; padding: 1.5rem; border: 1px solid #E1DFDD; border-radius: 2px; margin-bottom: 1.5rem; box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);">
        <h1 style="color: #323130; margin: 0; padding: 0; font-weight: 600; font-size: 1.75rem;">Product Analysis</h1>
        <p style="color: #605E5C; margin-top: 0.5rem; font-size: 0.875rem; margin-bottom: 0;">Product Performance & Revenue Insights</p>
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

    # Product KPIs
    section_header("Product Performance Metrics")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        st.metric("Total Revenue", f"₹{total_revenue(filtered):,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        unique_products = filtered["product_id"].nunique()
        st.metric("Unique Products", f"{unique_products}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="kpi-tile">', unsafe_allow_html=True)
        avg_product_revenue = (
            total_revenue(filtered) / unique_products if unique_products > 0 else 0
        )
        st.metric("Avg Revenue per Product", f"₹{avg_product_revenue:,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Revenue by Category
    section_header("Revenue by Product Category")
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    rev_cat = revenue_by_category(filtered)
    st.plotly_chart(bar_revenue_category(rev_cat), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Revenue by Sub-Category
    section_header("Revenue by Sub-Category")
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    rev_subcat = revenue_by_subcategory(filtered)
    st.plotly_chart(bar_revenue_subcategory(rev_subcat), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Top Products
    section_header("Top Products by Revenue")
    n_products = st.slider("**Number of top products to show:**", 5, 20, 10, key="product_slider")
    top_prod = top_n_products(filtered, n=n_products)

    col4, col5 = st.columns(2)
    with col4:
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        st.markdown(f"**Top {n_products} Products**", unsafe_allow_html=True)
        st.dataframe(top_prod, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col5:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(bar_top_products(top_prod), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Quantity vs Revenue Analysis
    section_header("Quantity vs Revenue Analysis")
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.plotly_chart(scatter_quantity_revenue(filtered), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Product Details Table
    section_header("Product Details")
    product_summary = (
        filtered.groupby(["product_id", "product_name", "category", "sub_category"])
        .agg(
            {
                "line_total": "sum",
                "quantity": "sum",
                "order_id": "nunique",
            }
        )
        .reset_index()
        .rename(
            columns={
                "line_total": "Total Revenue",
                "quantity": "Total Quantity",
                "order_id": "Order Count",
            }
        )
        .sort_values("Total Revenue", ascending=False)
    )
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.dataframe(product_summary, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()

