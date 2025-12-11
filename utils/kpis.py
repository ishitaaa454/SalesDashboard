import pandas as pd


def total_revenue(df: pd.DataFrame) -> float:
    return df["line_total"].sum()


def total_orders(df: pd.DataFrame) -> int:
    return df["order_id"].nunique()


def total_customers(df: pd.DataFrame) -> int:
    return df["customer_id"].nunique()


def average_order_value(df: pd.DataFrame) -> float:
    if df["order_id"].nunique() == 0:
        return 0.0
    return df["line_total"].sum() / df["order_id"].nunique()


def revenue_by_month(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("order_month")["line_total"]
        .sum()
        .reset_index()
        .sort_values("order_month")
    )


def revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
    )


def top_n_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["customer_id", "customer_name"])["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
        .head(n)
    )


def revenue_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
    )


def revenue_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("channel")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
    )


def revenue_by_subcategory(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("sub_category")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
    )


def top_n_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["product_id", "product_name", "category"])["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
        .head(n)
    )


def revenue_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("segment")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
    )


def orders_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("region")["order_id"]
        .nunique()
        .reset_index()
        .rename(columns={"order_id": "order_count"})
        .sort_values("order_count", ascending=False)
    )


def revenue_by_city(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby("city")["line_total"]
        .sum()
        .reset_index()
        .sort_values("line_total", ascending=False)
        .head(n)
    )
