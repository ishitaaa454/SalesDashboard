import os
import yaml
import pandas as pd

# Get the project root directory (two levels up from this file)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
CONFIG_PATH = os.path.join(PROJECT_ROOT, "config", "settings.yaml")


def load_config(path: str = CONFIG_PATH) -> dict:
    with open(path, "r") as f:
        config = yaml.safe_load(f)
    return config


def load_orders(order_paths):
    dfs = []
    for p in order_paths:
        # Resolve path relative to project root
        full_path = os.path.join(PROJECT_ROOT, p) if not os.path.isabs(p) else p
        df = pd.read_csv(full_path)
        dfs.append(df)
    orders = pd.concat(dfs, ignore_index=True)

    # Standard clean-up
    orders.columns = [c.strip().lower() for c in orders.columns]
    if "order_date" in orders.columns:
        orders["order_date"] = pd.to_datetime(orders["order_date"])
    return orders


def load_customers(path):
    # Resolve path relative to project root
    full_path = os.path.join(PROJECT_ROOT, path) if not os.path.isabs(path) else path
    df = pd.read_csv(full_path)
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def load_products(path):
    # Resolve path relative to project root
    full_path = os.path.join(PROJECT_ROOT, path) if not os.path.isabs(path) else path
    df = pd.read_csv(full_path)
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def load_all_data():
    config = load_config()

    orders = load_orders(config["data_paths"]["orders"])
    customers = load_customers(config["data_paths"]["customers"])
    products = load_products(config["data_paths"]["products"])

    return orders, customers, products
