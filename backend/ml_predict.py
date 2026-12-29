import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml" / "sales_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_revenue(year, month, orders, quantity):

    data = pd.DataFrame([{
        "Year": year,
        "Month": month,
        "Orders": orders,
        "Quantity": quantity
    }])

    prediction = model.predict(data)[0]

    return round(float(prediction), 2)