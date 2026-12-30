import pandas as pd
from pathlib import Path
from urllib.request import urlretrieve

import os

BASE_DIR = Path(__file__).resolve().parent.parent

if os.getenv("VERCEL"):
    DATA_DIR = Path("/tmp/retailiq-data")
else:
    DATA_DIR = BASE_DIR / "dataset"

DATA_PATH = DATA_DIR / "online_retail_II.csv"

DATA_URL = "https://huggingface.co/datasets/faiixali/retailiq-data/resolve/main/online_retail_II.csv"


def ensure_dataset():
    if not DATA_PATH.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        print("Downloading RetailIQ dataset...")
        urlretrieve(DATA_URL, DATA_PATH)
        print("Dataset downloaded successfully.")


def get_clean_sales():

    ensure_dataset()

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

def get_sales_data(
    country=None,
    search=None,
    start_date=None,
    end_date=None,
    page=1,
    page_size=20
):
    sales = get_clean_sales()

    if country:
        sales = sales[sales["Country"] == country]

    if search:
        sales = sales[
            sales["Description"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

    if start_date:
        sales = sales[
            sales["InvoiceDate"] >= pd.to_datetime(start_date)
        ]

    if end_date:
        sales = sales[
            sales["InvoiceDate"] < (
                pd.to_datetime(end_date) + pd.Timedelta(days=1)
            )
        ]

    total = len(sales)

    start = (page - 1) * page_size
    sales = sales.sort_values(
        "InvoiceDate", ascending=False
    ).iloc[start:start + page_size]

    records = []

    for _, row in sales.iterrows():
        records.append({
            "invoice": str(row["Invoice"]),
            "date": row["InvoiceDate"].strftime("%Y-%m-%d"),
            "product": str(row["Description"]),
            "quantity": int(row["Quantity"]),
            "price": round(float(row["Price"]), 2),
            "country": str(row["Country"]),
            "revenue": round(float(row["Revenue"]), 2)
        })

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "records": records
    }


def get_available_countries():
    sales = get_clean_sales()
    return sorted(sales["Country"].dropna().unique().tolist())