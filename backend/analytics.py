import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "online_retail_II.csv"


def get_clean_sales():

    df = pd.read_csv(DATA_PATH)
    df = df.drop_duplicates()

    sales = df[
        (~df["Invoice"].astype(str).str.startswith("C")) &
        (df["Quantity"] > 0) &
        (df["Price"] > 0)
    ].copy()

    sales["InvoiceDate"] = pd.to_datetime(sales["InvoiceDate"])
    sales["Revenue"] = sales["Quantity"] * sales["Price"]

    return sales


def get_sales_kpis():

    sales = get_clean_sales()

    total_revenue = sales["Revenue"].sum()
    total_orders = sales["Invoice"].nunique()
    aov = total_revenue / total_orders

    return {
        "total_revenue": round(float(total_revenue), 2),
        "total_orders": int(total_orders),
        "average_order_value": round(float(aov), 2)
    }


def get_monthly_revenue():

    sales = get_clean_sales()

    sales["Month"] = sales["InvoiceDate"].dt.to_period("M").astype(str)

    monthly = sales.groupby("Month")["Revenue"].sum().reset_index()

    return [
        {
            "month": row["Month"],
            "revenue": round(float(row["Revenue"]), 2)
        }
        for _, row in monthly.iterrows()
    ]

def get_monthly_orders():

    sales = get_clean_sales()

    sales["Month"] = sales["InvoiceDate"].dt.to_period("M").astype(str)

    monthly = sales.groupby("Month")["Invoice"].nunique().reset_index()

    return [
        {
            "month": row["Month"],
            "orders": int(row["Invoice"])
        }
        for _, row in monthly.iterrows()
    ]

def get_top_products():

    sales = get_clean_sales()

    products = (
        sales.groupby("Description")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )

    return [
        {
            "product": row["Description"],
            "revenue": round(float(row["Revenue"]), 2)
        }
        for _, row in products.iterrows()
    ]

def get_country_sales():

    sales = get_clean_sales()

    countries = (
        sales.groupby("Country")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
        .head(10)
    )

    return [
        {
            "country": row["Country"],
            "revenue": round(float(row["Revenue"]), 2)
        }
        for _, row in countries.iterrows()
    ]