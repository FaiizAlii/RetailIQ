import { useState, useEffect } from "react";

import {
  LayoutDashboard,
  ShoppingCart,
  Package,
  TrendingUp,
  Bot,
  Send,
  Brain
} from "lucide-react";

import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer
} from "recharts";

import "./App.css";

function App() {

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);

  const [kpis, setKpis] = useState(null);
  const [monthlyRevenue, setMonthlyRevenue] = useState([]);
  const [monthlyOrders, setMonthlyOrders] = useState([]);
  const [topProducts, setTopProducts] = useState([]);
  const [countrySales, setCountrySales] = useState([]);

  // ML Prediction States
  const [predictionInput, setPredictionInput] = useState({
    year: 2011,
    month: 12,
    orders: 1800,
    quantity: 25000
  });

  const [prediction, setPrediction] = useState(null);
  const [predictionLoading, setPredictionLoading] = useState(false);

  // Fetch Dashboard Data

  useEffect(() => {

    fetch("http://127.0.0.1:8000/kpis")
      .then(res => res.json())
      .then(data => setKpis(data))
      .catch(error => console.log(error));

    fetch("http://127.0.0.1:8000/monthly-revenue")
      .then(res => res.json())
      .then(data => setMonthlyRevenue(data))
      .catch(error => console.log(error));

    fetch("http://127.0.0.1:8000/monthly-orders")
      .then(res => res.json())
      .then(data => setMonthlyOrders(data))
      .catch(error => console.log(error));

    fetch("http://127.0.0.1:8000/top-products")
      .then(res => res.json())
      .then(data => setTopProducts(data))
      .catch(error => console.log(error));

    fetch("http://127.0.0.1:8000/country-sales")
      .then(res => res.json())
      .then(data => setCountrySales(data))
      .catch(error => console.log(error));

  }, []);

  // AI Chatbot

  const sendQuestion = async () => {

    if (!question.trim()) return;

    const userQuestion = question;

    setMessages(prev => [
      ...prev,
      { role: "user", text: userQuestion }
    ]);

    setQuestion("");

    try {

      const response = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: userQuestion
        })
      });

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();

      setMessages(prev => [
        ...prev,
        {
          role: "bot",
          text: data.answer,
          sources: data.sources
        }
      ]);

    } catch {

      setMessages(prev => [
        ...prev,
        {
          role: "bot",
          text: "Unable to connect to backend."
        }
      ]);

    }
  };

  // ML Revenue Prediction

  const handlePrediction = async () => {

    setPrediction(null);
    setPredictionLoading(true);

    try {

      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          year: Number(predictionInput.year),
          month: Number(predictionInput.month),
          orders: Number(predictionInput.orders),
          quantity: Number(predictionInput.quantity)
        })
      });

      if (!response.ok) {
        throw new Error("Prediction failed");
      }

      const data = await response.json();

      setPrediction(data.predicted_revenue);

    } catch (error) {

      console.log("Prediction Error:", error);
      setPrediction("Unable to generate prediction");

    } finally {

      setPredictionLoading(false);

    }
  };

  const handleInputChange = (e) => {

    setPredictionInput({
      ...predictionInput,
      [e.target.name]: e.target.value
    });

  };

  return (

    <div className="app">

      <aside className="sidebar">

        <h2>Retail<span>IQ</span></h2>

        <nav>

          <p className="active">
            <LayoutDashboard /> Dashboard
          </p>

          <p>
            <ShoppingCart /> Sales
          </p>

          <p>
            <Package /> Products
          </p>

          <p>
            <TrendingUp /> Predictions
          </p>

          <p>
            <Bot /> AI Assistant
          </p>

        </nav>

        <div className="sidebar-footer">
          <p>AI-Powered Retail Analytics</p>
        </div>

      </aside>

      <main className="main">

        <header>

          <div>
            <h1>Retail Intelligence Dashboard</h1>
            <p>
              Turning Retail Data into Smarter Business Decisions.
            </p>
          </div>

          <span className="status">
            ● System Ready
          </span>

        </header>

        {/* KPI CARDS */}

        <section className="cards">

          <div className="card">
            <ShoppingCart />
            <h3>Total Revenue</h3>

            <h2>
              {kpis
                ? "£" + kpis.total_revenue.toLocaleString("en-GB", {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2
                  })
                : "Loading..."}
            </h2>
          </div>

          <div className="card">
            <Package />
            <h3>Total Orders</h3>

            <h2>
              {kpis
                ? kpis.total_orders.toLocaleString()
                : "Loading..."}
            </h2>
          </div>

          <div className="card">
            <TrendingUp />
            <h3>Average Order Value</h3>

            <h2>
              {kpis
                ? "£" + kpis.average_order_value.toFixed(2)
                : "Loading..."}
            </h2>
          </div>

        </section>

        {/* MONTHLY REVENUE */}

        <section className="chart-section">

          <h2>Monthly Revenue Trend</h2>
          <p>Revenue performance over time</p>

          <div className="chart-container">

            {monthlyRevenue.length > 0 ? (

              <ResponsiveContainer width="100%" height={350}>

                <LineChart data={monthlyRevenue}>

                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="month" />

                  <YAxis
                    tickFormatter={value =>
                      "£" + (value / 1000).toFixed(0) + "k"
                    }
                  />

                  <Tooltip
                    formatter={value => [
                      "£" + Number(value).toLocaleString("en-GB"),
                      "Revenue"
                    ]}
                  />

                  <Line
                    type="monotone"
                    dataKey="revenue"
                    stroke="#38bdf8"
                    strokeWidth={3}
                    dot={{ r: 4 }}
                  />

                </LineChart>

              </ResponsiveContainer>

            ) : <p>Loading revenue chart...</p>}

          </div>

        </section>

        {/* MONTHLY ORDERS */}

        <section className="chart-section">

          <h2>Monthly Orders Trend</h2>
          <p>Number of orders placed each month</p>

          <div className="chart-container">

            {monthlyOrders.length > 0 ? (

              <ResponsiveContainer width="100%" height={350}>

                <LineChart data={monthlyOrders}>

                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="month" />
                  <YAxis />
                  <Tooltip />

                  <Line
                    type="monotone"
                    dataKey="orders"
                    stroke="#a78bfa"
                    strokeWidth={3}
                    dot={{ r: 4 }}
                  />

                </LineChart>

              </ResponsiveContainer>

            ) : <p>Loading orders chart...</p>}

          </div>

        </section>

        {/* TOP PRODUCTS */}

        <section className="chart-section">

          <h2>Top 10 Products</h2>
          <p>Products generating the highest revenue</p>

          <div className="chart-container">

            {topProducts.length > 0 ? (

              <ResponsiveContainer width="100%" height={450}>

                <BarChart data={topProducts} layout="vertical">

                  <CartesianGrid strokeDasharray="3 3" />

                  <XAxis
                    type="number"
                    tickFormatter={value =>
                      "£" + (value / 1000).toFixed(0) + "k"
                    }
                  />

                  <YAxis
                    type="category"
                    dataKey="product"
                    width={190}
                    tick={{ fontSize: 11 }}
                  />

                  <Tooltip />

                  <Bar
                    dataKey="revenue"
                    fill="#38bdf8"
                    radius={[0, 5, 5, 0]}
                  />

                </BarChart>

              </ResponsiveContainer>

            ) : <p>Loading products chart...</p>}

          </div>

        </section>

        {/* COUNTRY SALES */}

        <section className="chart-section">

          <h2>Top 10 Countries by Revenue</h2>
          <p>Countries generating the highest sales revenue</p>

          <div className="chart-container">

            {countrySales.length > 0 ? (

              <ResponsiveContainer width="100%" height={450}>

                <BarChart data={countrySales} layout="vertical">

                  <CartesianGrid strokeDasharray="3 3" />

                  <XAxis
                    type="number"
                    tickFormatter={value =>
                      "£" + (value / 1000000).toFixed(1) + "M"
                    }
                  />

                  <YAxis
                    type="category"
                    dataKey="country"
                    width={120}
                  />

                  <Tooltip />

                  <Bar
                    dataKey="revenue"
                    fill="#a78bfa"
                    radius={[0, 5, 5, 0]}
                  />

                </BarChart>

              </ResponsiveContainer>

            ) : <p>Loading country sales chart...</p>}

          </div>

        </section>

        {/* ML PREDICTION */}

        <section className="chart-section prediction-section">

          <h2>
            <Brain /> Revenue Prediction
          </h2>

          <p>
            Predict monthly revenue using Machine Learning.
          </p>

          <div className="prediction-form">

            <div>
              <label>Year</label>

              <input
                type="number"
                name="year"
                value={predictionInput.year}
                onChange={handleInputChange}
              />
            </div>

            <div>
              <label>Month (1-12)</label>

              <input
                type="number"
                name="month"
                min="1"
                max="12"
                value={predictionInput.month}
                onChange={handleInputChange}
              />
            </div>

            <div>
              <label>Expected Orders</label>

              <input
                type="number"
                name="orders"
                min="0"
                value={predictionInput.orders}
                onChange={handleInputChange}
              />
            </div>

            <div>
              <label>Expected Quantity</label>

              <input
                type="number"
                name="quantity"
                min="0"
                value={predictionInput.quantity}
                onChange={handleInputChange}
              />
            </div>

          </div>

          <button
            className="predict-button"
            onClick={handlePrediction}
            disabled={predictionLoading}
          >

            {predictionLoading
              ? "Predicting..."
              : "Predict Revenue"}

          </button>

          {prediction !== null && (

            <div className="prediction-result">

              <h3>Predicted Monthly Revenue</h3>

              <h2>
                {typeof prediction === "number"
                  ? "£" + prediction.toLocaleString("en-GB", {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2
                    })
                  : prediction}
              </h2>

            </div>

          )}

        </section>

        {/* AI CHATBOT */}

        <section className="chat-section">

          <h2>
            <Bot /> RetailIQ AI Assistant
          </h2>

          <p>
            Ask questions about retail business and sales concepts.
          </p>

          <div className="messages">

            {messages.length === 0 && (
              <p className="welcome">
                Welcome to RetailIQ! Ask me something about retail business.
              </p>
            )}

            {messages.map((msg, index) => (

              <div
                className={
                  msg.role === "user"
                    ? "message user"
                    : "message bot"
                }
                key={index}
              >

                <strong>
                  {msg.role === "user"
                    ? "You"
                    : "RetailIQ Assistant"}
                </strong>

                <p>{msg.text}</p>

                {msg.sources && (
                  <small>
                    Sources: {msg.sources.join(", ")}
                  </small>
                )}

              </div>

            ))}

          </div>

          <div className="chat-input">

            <input
              value={question}
              onChange={e => setQuestion(e.target.value)}
              onKeyDown={e => {
                if (e.key === "Enter") sendQuestion();
              }}
              placeholder="Ask RetailIQ AI..."
            />

            <button onClick={sendQuestion}>
              <Send />
            </button>

          </div>

        </section>

      </main>

    </div>

  );

}

export default App;