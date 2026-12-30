from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.analytics import (
    get_sales_kpis,
    get_monthly_revenue,
    get_monthly_orders,
    get_top_products,
    get_country_sales,
    get_sales_data,
    get_available_countries
)

from backend.ml_predict import predict_revenue


app = FastAPI(
    title="RetailIQ API",
    description="AI-Powered Retail Intelligence Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://retail-iq-two.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


class PredictionRequest(BaseModel):
    year: int
    month: int
    orders: int
    quantity: int


@app.get("/")
def home():
    return {"message": "RetailIQ API is running"}


@app.post("/ask")
def ask(data: Question):

    from rag.chatbot import ask_question

    question = data.question.lower()

    kpis = get_sales_kpis()

    if "average order value" in question or "aov" in question:
        answer = (
            f"The Average Order Value (AOV) is "
            f"£{kpis['average_order_value']:,.2f}."
        )
        sources = ["Live Retail Dataset"]

    elif (
        "total revenue" in question
        or "total sales" in question
        or "revenue" in question
    ):
        answer = (
            f"The total revenue is "
            f"£{kpis['total_revenue']:,.2f}."
        )
        sources = ["Live Retail Dataset"]

    elif (
        "total orders" in question
        or "how many orders" in question
        or "number of orders" in question
    ):
        answer = (
            f"The total number of orders is "
            f"{kpis['total_orders']:,}."
        )
        sources = ["Live Retail Dataset"]

    else:
        answer, sources = ask_question(data.question)

    return {
        "question": data.question,
        "answer": answer,
        "sources": sources
    }


@app.get("/kpis")
def sales_kpis():
    return get_sales_kpis()


@app.get("/monthly-revenue")
def monthly_revenue():
    return get_monthly_revenue()


@app.get("/monthly-orders")
def monthly_orders():
    return get_monthly_orders()


@app.get("/top-products")
def top_products():
    return get_top_products()


@app.get("/country-sales")
def country_sales():
    return get_country_sales()


@app.get("/sales")
def sales_data(
    country: str = None,
    search: str = None,
    start_date: str = None,
    end_date: str = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100)
):
    return get_sales_data(
        country=country,
        search=search,
        start_date=start_date,
        end_date=end_date,
        page=page,
        page_size=page_size
    )


@app.get("/countries")
def available_countries():
    return get_available_countries()


@app.post("/predict")
def predict(request: PredictionRequest):

    revenue = predict_revenue(
        request.year,
        request.month,
        request.orders,
        request.quantity
    )

    return {
        "predicted_revenue": revenue
    }