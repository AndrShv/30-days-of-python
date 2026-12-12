from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
BASE_DIT = Path(__file__).parent.parent
CSV_DIR = BASE_DIT / "pandas_practice" / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

delivered_data = ((data[data["status"] == "Доставлен"]).dropna(subset=["rating"]).copy())

delivered_data["orders_sum"] = data["unit_price"] * data["quantity"] * (1 - data["discount"])

grouped_delivered_data = (
    delivered_data.groupby("order_id").agg(
        customer_id=("customer_id", "first"),
        orders_sum=("orders_sum", "sum"),
        category=("category", "first"),
    ).head(10))

columns = ["customer_id", "orders_sum"]
print(grouped_delivered_data[columns])

