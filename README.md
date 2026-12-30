# RetailIQ
### AI-Powered Retail Intelligence Platform

RetailIQ is an AI-powered retail analytics platform that transforms raw retail transaction data into meaningful business insights using Data Science, Machine Learning, and Retrieval-Augmented Generation (RAG).

## Project Overview

RetailIQ analyzes the Online Retail II dataset to understand sales performance, revenue trends, product performance, and customer purchasing patterns.

The platform provides an interactive dashboard, machine learning-based revenue prediction, and an AI-powered assistant for retail-related questions.

## Live Application

- **Frontend Dashboard:** https://retail-iq-two.vercel.app/
- **Backend API:** https://retailiq-backend.vercel.app/
- **API Documentation:** https://retailiq-backend.vercel.app/docs

## Features

- **Data Cleaning:** Removes duplicate transactions, cancelled invoices, and invalid sales records.
- **Exploratory Data Analysis:** Analyzes retail trends and business patterns.
- **Interactive Dashboard:** Displays revenue, total orders, average order value, and interactive charts.
- **Sales Transactions:** Provides searchable transaction records with product, country, and date filters.
- **Machine Learning:** Predicts monthly revenue using Linear Regression.
- **AI Assistant:** Answers retail-related questions using a retrieval-based knowledge system and Groq LLM.
- **REST API:** Provides analytics, prediction, and chatbot functionality through FastAPI.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Recharts |
| Machine Learning | Scikit-learn |
| AI / RAG | LangChain, Groq |
| Backend | FastAPI |
| Frontend | React, Vite |
| Model Storage | Joblib |
| Version Control | Git, GitHub |
| Deployment | Vercel |

## Project Structure

```text
RetailIQ/
│
├── backend/
│   ├── analytics.py
│   ├── main.py
│   └── ml_predict.py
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
├── requirements.txt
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

**Note:** These are the current recorded evaluation results. Further validation is recommended before real-world business use.

## AI Assistant

The RetailIQ Assistant uses a retrieval-based approach to answer retail-related questions.

It retrieves relevant information from the retail knowledge base and uses the Groq language model to generate responses.

Numeric questions about the dataset, such as total revenue and total orders, are answered using backend analytics rather than relying on language-model guesses.

## Dataset

**Dataset:** Online Retail II

The dataset contains historical retail transaction records.

**Dataset Source:**

https://huggingface.co/datasets/faiixali/retailiq-data

The application uses the dataset for cleaning, analysis, dashboard metrics, and machine learning.

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/FaiizAlii/RetailIQ.git
cd RetailIQ
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never upload the `.env` file to GitHub.

### 5. Start the Backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173/
```

## Project Status

The core RetailIQ application has been implemented and deployed.

Completed components include:

- Data cleaning and analytics
- Interactive React dashboard
- Sales transaction filtering
- Machine learning revenue prediction
- RAG-based AI assistant
- FastAPI backend integration
- Frontend and backend deployment
- Functional dashboard navigation

## Author

Developed as an individual Introduction to Data Science semester project.

**GitHub Repository:**  
https://github.com/FaiizAlii/RetailIQ