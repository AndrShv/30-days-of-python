from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


np.random.seed(50)
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_DIR = BASE_DIR/"pandas_practice"/"csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

print(f"Head from data: \n{data.head(5)}")
print(f"All data columns: \n{data.columns}")

all_dates = data["order_date"]
tagger_customers = data["customer_id"].dropna().loc[:10].unique()

all_sales = data[
    (data["status"].loc[:10] == "Доставлен") &
    (data["customer_id"].isin(tagger_customers))
]

all_sales["profit"] = all_sales["unit_price"] - all_sales["discount"]

print(f"All_sales columns: \n{all_sales.columns}")
print(f"All_sales Head: \n{all_sales.head(5)}")

grouped_sales = all_sales.groupby("order_date").agg(
    total_orders_sum=("quantity", "sum"),
    date_list=("order_date", lambda x: list(x.dropna())),
    profit_for_users=("profit", "mean"),
).sort_values("total_orders_sum", ascending=False)
print(f"Grouped_sales columns: \n{grouped_sales.columns}")
print(f"Grouped_sales Head: \n{grouped_sales.head(5)}")
print(f"Grouped_sales shape\n {grouped_sales.shape}")

