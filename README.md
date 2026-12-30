# RetailIQ – Retail Intelligence Dashboard

An AI-powered Retail Intelligence Dashboard built using Python, FastAPI, React, and Machine Learning. RetailIQ transforms retail transaction data into meaningful business insights through interactive visualizations, sales analytics, revenue prediction, and an AI-powered assistant.

## 🚀 Live Demo

- **Frontend:** https://retail-iq-two.vercel.app/
- **Backend API:** https://retailiq-backend.vercel.app/
- **API Documentation:** https://retailiq-backend.vercel.app/docs

## 📌 Project Overview

RetailIQ is a retail analytics application developed to analyze the Online Retail II dataset.

The system provides useful insights into retail business performance, including revenue trends, monthly orders, top-performing products, and country-wise sales.

It also includes a Machine Learning model for revenue prediction and an AI Assistant that answers questions about retail business and sales concepts.

## ✨ Features

### 1. Interactive Dashboard
- Total Revenue
- Total Orders
- Average Order Value
- Monthly Revenue Trend
- Monthly Orders Trend
- Top 10 Products by Revenue
- Top 10 Countries by Revenue

### 2. Sales Transactions
- View retail transaction records.
- Search transactions by product.
- Filter records by country.
- Filter sales using start and end dates.
- Navigate through transaction pages.

### 3. Machine Learning – Revenue Prediction
- Predict monthly revenue using Machine Learning.
- Uses Linear Regression.
- Takes year, month, expected orders, and expected quantity as input.
- Displays predicted revenue.

### 4. AI-Powered Retail Assistant
- Answers questions about retail business.
- Explains sales and data analytics concepts.
- Uses Retrieval-Augmented Generation (RAG).
- Powered by Groq and LangChain.
- Uses a retail knowledge base to provide relevant answers.

## 🛠️ Technologies Used

### Frontend
- React.js
- Vite
- Recharts
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- Pandas
- NumPy
- Scikit-learn
- Joblib

### Artificial Intelligence
- Groq API
- LangChain
- Retrieval-Augmented Generation (RAG)

### Tools & Deployment
- Visual Studio Code
- Git
- GitHub
- Vercel

## 📊 Dataset

**Dataset:** Online Retail II

The dataset contains retail transaction records, including:
- Invoice Number
- Invoice Date
- Product Description
- Quantity
- Unit Price
- Customer Information
- Country

Dataset Source:

https://huggingface.co/datasets/faiixali/retailiq-data/resolve/main/online_retail_II.csv

## 📸 Project Screenshots

### 1. Dashboard & Monthly Revenue
![Dashboard](screenshots/dashboard.png)

### 2. Monthly Orders
![Monthly Orders](screenshots/monthly_orders.png)

### 3. Top 10 Products
![Top Products](screenshots/top_products.png)

### 4. Country Sales
![Country Sales](screenshots/country_sales.png)

### 5. Revenue Prediction
![Revenue Prediction](screenshots/prediction.png)

### 6. Sales Transactions
![Sales Transactions](screenshots/sales.png)

### 7. RetailIQ AI Assistant
![AI Assistant](screenshots/assistant.png)

## ⚙️ Installation & Setup

Follow these steps to run RetailIQ locally.

### 1. Clone the Repository

```bash
git clone https://github.com/FaiizAlii/RetailIQ.git
```

### 2. Open the Project Folder

```bash
cd RetailIQ
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Backend

```bash
uvicorn backend.main:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Run the Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend will run at:

```text
http://localhost:5173
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| POST | `/ask` | AI Assistant |
| GET | `/kpis` | Dashboard KPIs |
| GET | `/monthly-revenue` | Monthly revenue data |
| GET | `/monthly-orders` | Monthly order data |
| GET | `/top-products` | Top products |
| GET | `/country-sales` | Country-wise sales |
| GET | `/sales` | Sales transactions |
| GET | `/countries` | Available countries |
| POST | `/predict` | Revenue prediction |

## 📈 Dashboard Results

The deployed dashboard currently displays:

| Metric | Result |
|---|---:|
| Total Revenue | £20,476,260.45 |
| Total Orders | 40,077 |
| Average Order Value | £510.92 |

## 🤖 Machine Learning

RetailIQ uses a Linear Regression model to predict monthly revenue.

The model uses the following input features:

- Year
- Month
- Expected Orders
- Expected Quantity

The predicted revenue is displayed on the dashboard to support retail business analysis.

## 🧠 AI Assistant

The RetailIQ AI Assistant uses Retrieval-Augmented Generation (RAG).

It combines a retail knowledge base with a language model to answer questions related to retail analytics, sales, and data cleaning.

Technologies:
- LangChain
- Groq
- RAG

## 🎯 Project Objectives

- Analyze retail transaction data.
- Understand sales and revenue trends.
- Identify top-performing products and countries.
- Build a Machine Learning model for revenue prediction.
- Implement an AI-powered assistant.
- Present business insights through an interactive dashboard.

## 👨‍💻 Author

**Faiz Ali**

BS Data Science  
University of the Punjab

GitHub: https://github.com/FaiizAlii/RetailIQ

## 📌 Project Status

**Completed and Deployed**

RetailIQ is available online through Vercel.