# RetailIQ

### AI-Powered Retail Intelligence Platform

RetailIQ is a data-driven retail analytics platform that transforms raw retail transaction data into meaningful business insights using Data Science, Machine Learning, and Retrieval-Augmented Generation (RAG).

## Project Overview

RetailIQ analyzes the Online Retail II dataset to understand sales performance, revenue trends, product performance, and business patterns.

It provides an interactive dashboard, machine learning-based revenue prediction, and an AI-powered assistant that answers retail-related questions.

## Features

- **Data Cleaning:** Handles missing values, duplicates, cancellations, and invalid transactions.
- **Exploratory Data Analysis:** Visualizes important retail trends and patterns.
- **Sales Dashboard:** Displays revenue, total orders, average order value, and sales charts.
- **Machine Learning:** Predicts monthly revenue using Linear Regression.
- **AI Assistant:** Answers retail-related questions using RAG.
- **FAISS Vector Search:** Retrieves relevant information from the retail knowledge base.
- **REST API:** Provides backend functionality through FastAPI.

## Dashboard Screenshots

### Main Dashboard

![RetailIQ Dashboard](docs/screenshots/dashboard.png)

### Monthly Revenue

![Monthly Revenue](docs/screenshots/monthly-revenue.png)

### Monthly Orders

![Monthly Orders](docs/screenshots/monthly-orders.png)

### Top Products

![Top Products](docs/screenshots/top-products.png)

### Country Sales

![Country Sales](docs/screenshots/country-sales.png)

### ML Revenue Prediction

![ML Prediction](docs/screenshots/ml-prediction.png)

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Recharts |
| Machine Learning | Scikit-learn |
| AI / RAG | LangChain, FAISS, Ollama |
| Backend | FastAPI |
| Frontend | React, Vite |
| Model Storage | Joblib |
| Version Control | Git, GitHub |

## Project Structure

```text
RetailIQ/
│
├── backend/
│   ├── analytics.py
│   ├── main.py
│   └── ml_predict.py
│
├── dataset/
│   └── online_retail_II.csv
│
├── docs/
│   └── screenshots/
│       ├── dashboard.png
│       ├── monthly-revenue.png
│       ├── monthly-orders.png
│       ├── top-products.png
│       ├── country-sales.png
│       └── ml-prediction.png
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   └── package.json
│
├── ml/
│   ├── train_model.py
│   └── sales_model.pkl
│
├── notebook/
│   └── 01_data_understanding.ipynb
│
├── rag/
│   ├── chatbot.py
│   └── knowledge_base/
│       └── retail_guide.txt
│
└── README.md
```

## Machine Learning Model

RetailIQ uses Linear Regression to predict monthly revenue.

**Input Features:**

- Year
- Month
- Number of Orders
- Quantity Sold

**Model Evaluation:**

| Metric | Result |
|---|---:|
| MAE | 29,257.49 |
| RMSE | 31,166.46 |
| R² Score | 0.9882 |

**Note:** The model uses a small chronological test set, so further validation is needed before real-world business use.

## Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/FaiizAlii/RetailIQ.git

cd RetailIQ
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl joblib fastapi uvicorn langchain langchain-community langchain-text-splitters sentence-transformers faiss-cpu langchain-ollama
```

### 4. Setup Frontend

```bash
cd frontend

npm install
```

### 5. Start Frontend

```bash
npm run dev
```

Frontend:

```text
http://localhost:5173/
```

### 6. Start Backend

Open another terminal in the project root, activate the virtual environment, and run:

```bash
python -m uvicorn backend.main:app --reload
```

Backend API documentation:

```text
http://127.0.0.1:8000/docs
```

**Additional Requirement:** Install Ollama and download the `llama3.2:1b` model before running the RAG chatbot.

```bash
ollama pull llama3.2:1b
```

## Dataset

The project uses the Online Retail II dataset containing retail transaction records.

Dataset file:

```text
dataset/online_retail_II.csv
```

The dataset is not included in the GitHub repository. Users need to obtain the dataset separately and place it in the dataset folder.

## Project Status

Core data analysis, machine learning, RAG chatbot, backend APIs, and frontend dashboard have been implemented.

Further improvements include deployment, additional testing, and documentation.

## Author

Developed as an individual Introduction to Data Science semester project.

**GitHub:** https://github.com/FaiizAlii/RetailIQ