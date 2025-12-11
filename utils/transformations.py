import pandas as pd


def prepare_sales_fact(orders, customers, products):
    # Compute line_total = quantity * unit_price * (1 - discount)
    orders["line_total"] = orders["quantity"] * orders["unit_price"] * (1 - orders["discount"].fillna(0))

    # Merge with customers
    df = orders.merge(customers, on="customer_id", how="left")

    # Merge with products
    df = df.merge(products, on="product_id", how="left")

    # Create year, month, etc.
    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    return df


def filter_data(df, date_range=None, regions=None, categories=None, channels=None):
    filtered = df.copy()

    if date_range is not None and len(date_range) == 2:
        start, end = date_range
        # Convert date objects to pandas Timestamp for proper comparison
        if start is not None:
            start = pd.Timestamp(start)
            filtered = filtered[filtered["order_date"] >= start]
        if end is not None:
            end = pd.Timestamp(end)
            filtered = filtered[filtered["order_date"] <= end]

    if regions:
        filtered = filtered[filtered["region"].isin(regions)]

    if categories:
        filtered = filtered[filtered["category"].isin(categories)]

    if channels:
        filtered = filtered[filtered["channel"].isin(channels)]

    return filtered
