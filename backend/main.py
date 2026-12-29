from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel



from backend.analytics import (
    get_sales_kpis,
    get_monthly_revenue,
    get_monthly_orders,
    get_top_products,
    get_country_sales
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