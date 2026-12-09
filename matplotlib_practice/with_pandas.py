from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(50)
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_DIR = BASE_DIR / "pandas_practice" / "csv"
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
    profit_for_users_min=("profit", "min"),
    profit_for_users_max=("profit", "max"),
    profit_for_users_mean=("profit", "mean"),
).sort_values("total_orders_sum", ascending=False)
print(f"Grouped_sales columns: \n{grouped_sales.columns}")
print(f"Grouped_sales Head: \n{grouped_sales.head(5)}")
print(f"Grouped_sales shape\n {grouped_sales.shape}")

fig, ax = plt.subplots(1, 2, figsize=(10, 5))
ax[0].plot(
    grouped_sales["date_list"].index,
    grouped_sales["total_orders_sum"],
    color="blue",
    linewidth=2,
    label="Total Orders",
    linestyle="--",
    alpha=0.5,
)
ax[0].grid(color="red", linestyle="--", linewidth=0.5)
ax[0].legend()
columns_colors = ["red", "blue", "green"]
widths = 0.25
x = np.arange(len(grouped_sales.index))

bar1 = ax[1].bar(
    x - widths,
    grouped_sales["profit_for_users_mean"],
    label="Mean",
    edgecolor="black",
    color=columns_colors[0],
    width=widths,
    linewidth=1,
    alpha=0.5,
)
bar2 = ax[1].bar(
    x,
    grouped_sales["profit_for_users_max"],
    label="Max",
    edgecolor="black",
    color=columns_colors[1],
    width=widths,
    linewidth=1,
    alpha=0.5,
)
bar3 = ax[1].bar(
    x + widths,
    grouped_sales["profit_for_users_min"],
    label="Min",
    edgecolor="black",
    color=columns_colors[2],
    width=widths,
    linewidth=1,
    alpha=0.5,
)
ax[1].set_xticks(x)
ax[1].set_xticklabels(grouped_sales.index, rotation=45, ha="right")
ax[1].legend()
ax[1].set_title("Grouped Bars with Mean/Max/Min users' profit")

fig.tight_layout()
plt.show()