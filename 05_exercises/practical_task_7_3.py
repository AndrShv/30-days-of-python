from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIT = Path(__file__).parent.parent
CSV_DIR = BASE_DIT / "pandas_practice" / "csv"

data = pd.read_csv(CSV_DIR / "orders.csv").copy()
data["month"] = pd.to_datetime(data["order_date"]).dt.to_period("M").astype(str)

grouped_data = data.groupby("month").agg(
    total_month_amount=("total_amount", "sum"),
    orders_count=("order_id", "count"),
    avg_month_amount=("total_amount", "mean"),
    min_month_amount=("total_amount", "min"),
    max_month_amount=("total_amount", "max"),
)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

months = grouped_data["total_month_amount"].index
amounts = grouped_data["total_month_amount"].to_numpy()
print(amounts)


line_chart = ax1.plot(
    months,
    amounts,
    marker="o",
    linestyle="--",
    linewidth=1.2,
    color="orange",
    alpha=0.6,
    label="Total month amount",
)
x = grouped_data["total_month_amount"].idxmax()
y = grouped_data["total_month_amount"].max()

ax1_arrow = ax1.annotate(
    text="Max Point",
    xy=(x,y),
    xytext=(-20, -55),
    textcoords="offset points",
    arrowprops=dict(
        arrowstyle="->",
        color="blue",
        linewidth=2
    ),
    fontsize=10,
    color="red",
    fontweight="bold"
)

mean_val = float(np.mean(amounts))
ax1.text(
    0.5,
    0.90,
    f"Средняя выручка: {mean_val:.2f}",
    transform=ax1.transAxes,
    fontsize=10,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.8),
)

ax1.set_title(
    label="Total Amount Per Month",
    fontsize=14,
    fontweight="bold",
    color="purple",
)

ax1.legend(loc="best",
             frameon=True,
             fancybox=True,
             shadow=True,
             fontsize=10,
             )
ax1.tick_params(axis="x", rotation=90)
ax1.grid(True, alpha=0.3)
fig.tight_layout()
plt.show()