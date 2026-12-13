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


all_cities = data["city"].unique()
all_values = grouped_data["total_orders_amount"].values
all_colors = ["red", "green", "blue", "purple", "pink"]
fig, (ax1, ax2) = plt.subplots(1,2,figsize=(10, 5))
explode = (0.25, 0, 0, 0, 0)

total = len(all_values)
pie_chart = ax1.pie(
    all_values,
    labels=all_cities,
    colors=all_colors,
    explode=explode,
    autopct=lambda p: f"{p:.1f}%\n({p * total / 100:.0f})",
    wedgeprops=dict(
        edgecolor="black",
        linewidth=0.4,
        width=0.4
    ),
    pctdistance=0.78,
    labeldistance=1.08,
    startangle=90,
    counterclock=False,
    textprops=dict(fontsize=11),


)
ax1.set_title("Sales Distribution by Cities", fontsize=14, fontweight="bold")

fig.tight_layout()

plt.show()

