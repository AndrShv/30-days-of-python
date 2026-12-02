
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
orders = pd.read_csv(CSV_DIR / "orders1.csv")
customers = pd.read_csv(CSV_DIR / "customers1.csv")
products = pd.read_csv(CSV_DIR / "products1.csv")

left_merged = pd.merge(orders, customers, on="customer_id", how="left", suffixes=("_order", "_customer"))
inner_merged = pd.merge(orders, customers, on="customer_id", how="inner", suffixes=("_order", "_customer"))

print("Строк в orders:", len(orders))
print("Строк при left join с customers:", len(left_merged))
print("Строк при inner join с customers:", len(inner_merged))