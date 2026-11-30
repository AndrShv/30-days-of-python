from pathlib import Path
import pandas as pd

csv_path = Path(__file__).parent / "orders.csv"
data = pd.read_csv(csv_path)

orders_per_customer = (
    data.groupby("customer_id")["product"]
    .count()
    .sort_values(ascending=False)
    .to_dict()
)
print(orders_per_customer)