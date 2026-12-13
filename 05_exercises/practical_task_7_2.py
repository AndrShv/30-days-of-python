from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
BASE_DIR = Path(__file__).parent.parent
CSV_DIR = BASE_DIR / "pandas_practice" / "csv"

data = pd.read_csv(CSV_DIR / "orders.csv").copy()


grouped_data = (data.groupby("city")
    .agg(
    total_orders_amount = ("order_id", "count"),
    avg_income = ("total_amount", "mean"),
    avg_rating = ("rating", "mean")
    )
)
print(grouped_data.head(10))
