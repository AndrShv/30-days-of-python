from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
BASE_DIR = Path(__file__).parent.parent
CSV_DIR = BASE_DIR / "pandas_practice" / "csv"

data = pd.read_csv(CSV_DIR / "orders.csv").copy()


delivered_data = data[data["status"] == "Доставлен"]

# 2. Делим доставленные заказы на две группы по is_returned
not_returned = delivered_data[delivered_data["is_returned"] == False]
returned = delivered_data[delivered_data["is_returned"] == True]


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

scattered1_ax1 = ax1.scatter(
    x = not_returned["quantity"],
    y = not_returned["total_amount"],
    alpha = 0.7,
    c = "green",
    edgecolor='black',
    linewidth=2,
    label="Без возврата (False)"
)
scattered2_ax1 = ax1.scatter(
    x = returned["quantity"],
    y = returned["total_amount"],
    alpha = 0.7,
    c = "red",
    edgecolor='black',
    linewidth=2,
    label = "С Возврпатоом (True)"
)

ax1.legend(loc="best")
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.set(xlabel='Quantity', ylabel='Total_amount', title='Scatter Plot Example 2 with Random Data, Colors and Sizes')


plt.show()




