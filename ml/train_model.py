import pandas as pd
import joblib
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "online_retail_II.csv"
MODEL_PATH = BASE_DIR / "ml" / "sales_model.pkl"

df = pd.read_csv(DATA_PATH)
df = df.drop_duplicates()

sales = df[
    (~df["Invoice"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

sales["InvoiceDate"] = pd.to_datetime(sales["InvoiceDate"])
sales["Revenue"] = sales["Quantity"] * sales["Price"]

sales["Month"] = sales["InvoiceDate"].dt.to_period("M")

monthly = sales.groupby("Month").agg(
    Revenue=("Revenue", "sum"),
    Orders=("Invoice", "nunique"),
    Quantity=("Quantity", "sum")
).reset_index()

monthly["Year"] = monthly["Month"].dt.year
monthly["Month"] = monthly["Month"].dt.month

monthly = monthly.iloc[:-1]

X = monthly[["Year", "Month", "Orders", "Quantity"]]
y = monthly["Revenue"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("RMSE:", mean_squared_error(y_test, predictions) ** 0.5)
print("R2:", r2_score(y_test, predictions))

joblib.dump(model, MODEL_PATH)

print("Model saved successfully:", MODEL_PATH)