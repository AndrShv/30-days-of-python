from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_DIR = BASE_DIR / "pandas_practice" / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

print(f"Head from data: \n{data.head(5)}")
print(f"All data columns: \n{data.columns}")

subset = data.iloc[:50]
all_sales = subset[subset["status"] == "Доставлен"].copy()
all_sales["profit"] = all_sales["unit_price"] - (
    all_sales["unit_price"] * all_sales["discount"]
)

print(f"All_sales columns: \n{all_sales.columns}")
print(f"All_sales Head: \n{all_sales.head(5)}")
print(
    "Profit stats per product:\n",
    all_sales.groupby("product")["profit"].agg(["count", "min", "mean", "max"]),
)

grouped_sales = (
    all_sales.groupby("product")
    .agg(
        total_orders_sum=("quantity", "sum"),
        profit_for_users_min=("profit", "min"),
        profit_for_users_max=("profit", "max"),
        profit_for_users_mean=("profit", "mean"),
    )
)

print(f"Grouped_sales columns: \n{grouped_sales.columns}")
print(f"Grouped_sales Head: \n{grouped_sales.head(5)}")
print(f"Grouped_sales shape\n {grouped_sales.shape}")

fig, ax = plt.subplots(1, 2, figsize=(12, 5))
x = np.arange(len(grouped_sales.index))

ax[0].plot(
    x,
    grouped_sales["total_orders_sum"],
    color="blue",
    linewidth=2,
    label="Total Orders",
    linestyle="--",
    alpha=0.5,
)
ax[0].set_xticks(x)
ax[0].set_xticklabels(grouped_sales.index, rotation=45, ha="right")
ax[0].set_xlabel("Product")
ax[0].set_ylabel("Quantity")
ax[0].set_title("Total Orders Sum by Product")
ax[0].grid(color="red", linestyle="--", linewidth=0.5)
ax[0].legend()

columns_colors = ["red", "blue", "green"]
widths = 0.25

ax[1].bar(
    x - widths,
    grouped_sales["profit_for_users_mean"],
    label="Mean",
    edgecolor="black",
    color=columns_colors[0],
    width=widths,
    linewidth=1,
    alpha=0.5,
)
ax[1].bar(
    x,
    grouped_sales["profit_for_users_max"],
    label="Max",
    edgecolor="black",
    color=columns_colors[1],
    width=widths,
    linewidth=1,
    alpha=0.5,
)
ax[1].bar(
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
ax[1].set_xlabel("Product")
ax[1].set_ylabel("Unit Profit")
ax[1].set_title("Grouped Bars with Mean/Max/Min Profit by Product")
ax[1].legend()

fig.tight_layout()
plt.show()