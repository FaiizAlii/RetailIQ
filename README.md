# RetailIQ
### AI-Powered Retail Intelligence & Sales Analytics Platform

RetailIQ is an AI-powered retail analytics platform designed to transform raw retail transaction data into meaningful business insights.

Built with Python, FastAPI, React, and Machine Learning, the platform helps users explore sales performance, monitor revenue trends, analyze products, and predict future revenue through an interactive dashboard.

It also features an AI-powered assistant that combines general AI knowledge, Retrieval-Augmented Generation (RAG), and live retail data to answer questions about data science, retail analytics, and business concepts.

---

## 🚀 Live Demo

- **Frontend:** https://retail-iq-two.vercel.app/
- **Backend API:** https://retailiq-backend.vercel.app/
- **API Documentation:** https://retailiq-backend.vercel.app/docs
- **GitHub Repository:** https://github.com/FaiizAlii/RetailIQ

---

## 📌 Project Overview

RetailIQ was developed as an Introduction to Data Science project using the Online Retail II dataset.

The platform provides an interactive environment for exploring retail transactions and understanding business performance through data visualization and analytics.

Beyond traditional dashboards, RetailIQ integrates a Machine Learning model for revenue prediction and an AI Assistant that can answer general knowledge questions, retrieve information from a retail knowledge base, and provide selected insights directly from the live dataset.

The goal is to make retail data easier to understand and turn complex transaction records into useful business insights.

---

## ✨ Key Features

### 1. Interactive Analytics Dashboard

The dashboard provides an overview of retail business performance through:

- Total Revenue
- Total Orders
- Average Order Value (AOV)
- Monthly Revenue Trends
- Monthly Order Trends
- Top 10 Products by Revenue
- Top 10 Countries by Revenue

Interactive charts make it easier to identify patterns and understand business performance.

### 2. Sales Transaction Management

Users can explore individual retail transactions through a dedicated sales section.

Features include:

- View sales transaction records.
- Search transactions by product.
- Filter transactions by country.
- Apply start-date and end-date filters.
- Navigate records using pagination.

### 3. Machine Learning – Revenue Prediction

RetailIQ uses a Linear Regression model to estimate monthly revenue.

**Input Features:**
- Year
- Month
- Expected Orders
- Expected Quantity

The model processes these inputs and returns a predicted revenue value through the application.

### 4. AI-Powered Retail Assistant

RetailIQ includes an AI Assistant powered by Groq and LangChain.

It supports three types of information:

- **General AI Knowledge:** Answers questions about Artificial Intelligence, Machine Learning, Data Science, Python, and technology.
- **RAG-Based Knowledge Retrieval:** Retrieves relevant information from the project's retail knowledge base.
- **Live Retail Dataset:** Answers selected business questions using actual dataset metrics, including revenue, orders, and Average Order Value.

The assistant also provides source attribution to indicate whether an answer comes from general knowledge, the retail knowledge base, or live dataset information.

---

## 🛠️ Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- Recharts
- CSS

### Backend
- Python
- FastAPI
- Pandas
- NumPy

### Machine Learning
- Scikit-learn
- Linear Regression
- Joblib

### Artificial Intelligence
- Groq API
- LangChain
- Retrieval-Augmented Generation (RAG)
- Python Regular Expressions

### Tools & Deployment
- Visual Studio Code
- Git
- GitHub
- Vercel

---

## 📊 Dataset

**Dataset Name:** Online Retail II

RetailIQ uses the Online Retail II dataset, which contains historical retail transaction records.

The dataset includes information such as:

- Invoice Number
- Invoice Date
- Product Description
- Quantity
- Unit Price
- Customer Information
- Country

**Dataset Source:**

https://huggingface.co/datasets/faiixali/retailiq-data/resolve/main/online_retail_II.csv

### Data Cleaning & Preparation

Before performing analysis, the dataset goes through a cleaning and preparation process.

The process includes:

- Removing duplicate records.
- Handling missing product descriptions.
- Converting invoice dates into datetime format.
- Identifying cancelled transactions.
- Separating returns from valid sales.
- Filtering invalid quantities and prices.
- Calculating transaction revenue.

Revenue is calculated using quantity multiplied by unit price.

Cancelled transactions and priced returns are analyzed separately to distinguish gross revenue from net revenue.

---

## 📸 Project Screenshots

### 1. Dashboard & Monthly Revenue
![RetailIQ Dashboard](screenshots/dashboard.png)

### 2. Monthly Orders
![Monthly Orders](screenshots/monthly_orders.png)

### 3. Top 10 Products
![Top Products](screenshots/top_products.png)

### 4. Country-wise Sales
![Country Sales](screenshots/country_sales.png)

### 5. Revenue Prediction
![Revenue Prediction](screenshots/prediction.png)

### 6. Sales Transactions
![Sales Transactions](screenshots/sales.png)

### 7. AI-Powered Assistant
![RetailIQ AI Assistant](screenshots/assistant.png)

---

## 📈 Dashboard Performance

The deployed dashboard currently displays the following results:

| Metric | Value |
|---|---:|
| Total Revenue | £20,476,260.45 |
| Total Orders | 40,077 |
| Average Order Value | £510.92 |

These figures represent the dashboard's gross sales metrics.

---

## 🤖 Machine Learning

RetailIQ uses a Linear Regression model to predict monthly revenue.

The model considers four input features:

| Feature | Description |
|---|---|
| Year | Target year |
| Month | Target month |
| Orders | Expected number of orders |
| Quantity | Expected quantity sold |

The trained model generates a revenue prediction based on the provided inputs.

This feature demonstrates how Machine Learning can be integrated into a retail analytics application to support business forecasting.

---

## 🧠 AI Assistant & RAG Architecture

The RetailIQ Assistant combines a Large Language Model (LLM) with a lightweight Retrieval-Augmented Generation workflow.

### How It Works

1. The user submits a question through the frontend.
2. The FastAPI backend receives the question.
3. The assistant checks whether the question requires a live dataset metric.
4. For general questions, the Groq-powered language model generates an answer using its general knowledge.
5. For relevant retail questions, the system retrieves matching text chunks from `retail_guide.txt`.
6. The retrieved context is passed to the language model to generate a contextual answer.
7. The response is returned with source attribution.

### Knowledge Sources

| Source | Purpose |
|---|---|
| General AI Knowledge | General technology and data science questions |
| retail_guide.txt | Retail concepts and project knowledge |
| Live Retail Dataset | Selected live business metrics |

### Example Questions

- What is Artificial Intelligence?
- What is Machine Learning?
- What is data cleaning?
- Why is data preprocessing important?
- What is Average Order Value?
- What is the total revenue?

The assistant is designed to make both general learning and retail data exploration easier through a conversational interface.

---

## 🔗 API Endpoints

RetailIQ uses FastAPI to expose its backend functionality.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| POST | `/ask` | AI Assistant |
| GET | `/kpis` | Dashboard KPIs |
| GET | `/monthly-revenue` | Monthly revenue data |
| GET | `/monthly-orders` | Monthly order data |
| GET | `/top-products` | Top-performing products |
| GET | `/country-sales` | Country-wise sales |
| GET | `/sales` | Sales transactions |
| GET | `/countries` | Available countries |
| POST | `/predict` | Revenue prediction |

---

## ⚙️ Installation & Setup

Follow these steps to run RetailIQ locally.

### 1. Clone the Repository

```bash
git clone https://github.com/FaiizAlii/RetailIQ.git
```

### 2. Navigate to the Project

```bash
cd RetailIQ
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root or configure the environment variable through your deployment settings.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 7. Start the Backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 8. Start the Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## 🎯 Project Objectives

The main objectives of RetailIQ are:

- Explore and understand real-world retail transaction data.
- Perform data cleaning and preprocessing.
- Analyze sales and revenue trends.
- Identify top-performing products and countries.
- Build an interactive analytics dashboard.
- Apply Machine Learning for revenue prediction.
- Implement a RAG-based AI Assistant.
- Connect AI functionality with live retail dataset metrics.
- Deploy a full-stack data science application.

---

## 👨‍💻 Author

**Faiz Ali**

BS Data Science  
University of the Punjab

GitHub: https://github.com/FaiizAlii

---

## 📌 Project Status

**Completed and Deployed**

RetailIQ is deployed on Vercel and provides an integrated environment for retail analytics, data visualization, Machine Learning-based revenue prediction, and AI-powered question answering.

Built as an academic Data Science project to demonstrate the practical application of data analysis, Machine Learning, and Generative AI in retail business intelligence.