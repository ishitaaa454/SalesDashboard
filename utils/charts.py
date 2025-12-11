import plotly.express as px
import pandas as pd


def _apply_common_layout(fig, title: str, xaxis_title: str, yaxis_title: str):
    """Apply common styling to all charts."""
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18, 'color': '#1f2937', 'family': 'Arial, sans-serif'}
        },
        xaxis_title=xaxis_title,
        yaxis_title=yaxis_title,
        font=dict(family="Arial, sans-serif", size=12, color="#4b5563"),
        plot_bgcolor='rgba(248, 249, 250, 0.5)',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis=dict(
            showgrid=True,
            gridcolor='rgba(0, 0, 0, 0.1)',
            gridwidth=1,
            showline=True,
            linecolor='rgba(0, 0, 0, 0.2)',
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='rgba(0, 0, 0, 0.1)',
            gridwidth=1,
            showline=True,
            linecolor='rgba(0, 0, 0, 0.2)',
        ),
        margin=dict(l=10, r=10, t=50, b=10),
    )
    return fig


def line_revenue_month(df: pd.DataFrame):
    fig = px.line(
        df,
        x="order_month",
        y="line_total",
        markers=True,
        color_discrete_sequence=['#667eea'],
        line_shape='spline',
    )
    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>'
    )
    fig = _apply_common_layout(fig, "Revenue Trend by Month", "Month", "Revenue (₹)")
    return fig


def bar_revenue_category(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="category",
        y="line_total",
        color="category",
        color_discrete_sequence=px.colors.qualitative.Set3,
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Revenue by Product Category", "Category", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    return fig


def bar_top_customers(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="customer_name",
        y="line_total",
        color="line_total",
        color_continuous_scale="Blues",
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Top Customers by Revenue", "Customer", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    fig.update_xaxes(tickangle=45)
    return fig


def bar_revenue_region(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="region",
        y="line_total",
        color="line_total",
        color_continuous_scale="Blues",
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Revenue by Region", "Region", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    return fig


def bar_revenue_channel(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="channel",
        y="line_total",
        color="channel",
        color_discrete_map={"Online": "#667eea", "Store": "#f093fb", "Distributor": "#4facfe"},
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Revenue by Sales Channel", "Channel", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    return fig


def bar_revenue_subcategory(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="sub_category",
        y="line_total",
        color="line_total",
        color_continuous_scale="Viridis",
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Revenue by Sub-Category", "Sub-Category", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    fig.update_xaxes(tickangle=45)
    return fig


def bar_top_products(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="product_name",
        y="line_total",
        color="category",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Category: %{customdata[0]}<br>Revenue: ₹%{y:,.0f}<extra></extra>',
        customdata=df[['category']],
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Top Products by Revenue", "Product", "Revenue (₹)")
    fig.update_xaxes(tickangle=45)
    return fig


def pie_revenue_segment(df: pd.DataFrame):
    fig = px.pie(
        df,
        values="line_total",
        names="segment",
        color_discrete_sequence=px.colors.qualitative.Pastel,
        hole=0.4,
    )
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Revenue: ₹%{value:,.0f}<br>Percentage: %{percent}<extra></extra>',
        marker=dict(line=dict(color='#FFFFFF', width=2)),
    )
    fig.update_layout(
        title={
            'text': 'Revenue Distribution by Customer Segment',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18, 'color': '#1f2937', 'family': 'Arial, sans-serif'}
        },
        font=dict(family="Arial, sans-serif", size=12, color="#4b5563"),
        plot_bgcolor='rgba(248, 249, 250, 0.5)',
        paper_bgcolor='white',
        margin=dict(l=10, r=10, t=50, b=10),
    )
    return fig


def bar_orders_region(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="region",
        y="order_count",
        color="order_count",
        color_continuous_scale="Greens",
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Orders: %{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Order Count by Region", "Region", "Number of Orders")
    fig.update_layout(showlegend=False)
    return fig


def bar_revenue_city(df: pd.DataFrame):
    fig = px.bar(
        df,
        x="city",
        y="line_total",
        color="line_total",
        color_continuous_scale="Viridis",
    )
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Revenue: ₹%{y:,.0f}<extra></extra>',
        marker_line_color='rgba(0, 0, 0, 0.2)',
        marker_line_width=1.5,
    )
    fig = _apply_common_layout(fig, "Top Cities by Revenue", "City", "Revenue (₹)")
    fig.update_layout(showlegend=False)
    fig.update_xaxes(tickangle=45)
    return fig


def scatter_quantity_revenue(df: pd.DataFrame):
    """Scatter plot of quantity vs revenue per order."""
    fig = px.scatter(
        df,
        x="quantity",
        y="line_total",
        color="category",
        size="unit_price",
        hover_data=["product_name", "region"],
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    fig.update_traces(
        hovertemplate='<b>%{customdata[0]}</b><br>Region: %{customdata[1]}<br>Quantity: %{x}<br>Revenue: ₹%{y:,.0f}<br>Unit Price: ₹%{marker.size:,.0f}<extra></extra>',
        marker=dict(line=dict(width=1, color='rgba(0, 0, 0, 0.2)')),
    )
    fig = _apply_common_layout(fig, "Quantity vs Revenue Analysis", "Quantity", "Revenue (₹)")
    return fig
