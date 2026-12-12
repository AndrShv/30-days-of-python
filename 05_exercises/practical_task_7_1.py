from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

BASE_DIT = Path(__file__).parent.parent
CSV_DIR = BASE_DIT / "pandas_practice" / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

delivered_data = ((data[data["status"] == "Доставлен"]).dropna(subset=["rating"]).copy())

delivered_data["orders_sum"] = delivered_data["unit_price"] * delivered_data["quantity"] * (
            1 - delivered_data["discount"])

grouped_delivered_data = (
    delivered_data.groupby("order_id").agg(
        customer_id=("customer_id", "first"),
        orders_sum=("orders_sum", "sum"),
        category=("category", "first"),
    ).head(10))

columns = ["customer_id", "orders_sum"]
print(grouped_delivered_data[columns])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

summary_data_for_bar1 = (
    delivered_data.groupby("category")["orders_sum"]
    .sum()
    .sort_values(ascending=False)
)
summary_data_for_bar2 = (
    delivered_data.groupby("payment_method")
    .agg(
        mean_rating=("rating", "mean"),
        min_rating=("rating", "min"),
        max_rating=("rating", "max"),
    )
)

x_position = np.arange(len(summary_data_for_bar2))

bar1 = ax1.bar(
    summary_data_for_bar1.index,  # Ось X: 4 уникальные категории
    summary_data_for_bar1.values,  # Ось Y: 4 суммы выручки (числа)
    color="blue",
    width=0.8,
    edgecolor="black",
    alpha=0.7,
    linewidth=0.5,
    label="Выручка",
)
ax1.bar_label(bar1, fmt="%.0f", padding=3, fontsize=9)
ax1.text(
    0.95,
    0.90,
    f"Всего: {summary_data_for_bar1.sum():,.0f}",
    transform=ax1.transAxes,
    ha="right",
    bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.6),
)
ax1.set(xlabel="Categories", ylabel="Values", title="Выручка по категориям")
ax1.set_ylim(0, summary_data_for_bar1.max() * 1.15)
ax1.tick_params(axis="x", rotation=30)
ax1.grid(axis="y", linestyle="--", alpha=0.6)
ax1.legend(loc="upper left")



width = 0.2
bar2_1 = ax2.bar(
    x_position - width,
    summary_data_for_bar2["mean_rating"],
    color="red",
    width=width,
    edgecolor="black",
    alpha=0.7,
    linewidth=0.5,
    label="AVG Rating",
)
bar2_2 = ax2.bar(
    x_position,
    summary_data_for_bar2["min_rating"],
    color="orange",
    width=width,
    edgecolor="black",
    alpha=0.7,
    linewidth=0.2,
    label="MIN Rating",
)
bar2_3 = ax2.bar(
    x_position + width,
    summary_data_for_bar2["max_rating"],
    color="purple",
    width=width,
    edgecolor="black",
    alpha=0.7,
    linewidth=0.5,
    label="MAX Rating",
)

ax2.set(xlabel="Payment Method", ylabel="Rating", title="Рейтинг по способам оплаты")
ax2.set_xticks(x_position, labels=summary_data_for_bar2.index, rotation=30)
ax2.set_ylim(3.0, 5.5)
ax2.grid(axis="y", linestyle="--", alpha=0.6)
ax2.legend(loc="upper right")


fig.tight_layout()
plt.show()
