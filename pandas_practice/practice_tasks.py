from pathlib import Path

import pandas as pd
import numpy as np

from pandas_practice.merge_join import customers, orders

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

# Задача 1. Выгодные заказы в конкретном городе
# 1) Найди все заказы в Харькове
# 2) Скидка (discount) больше 0
# 3) Заказ не отменён
data_with_discount_from_city = data[
    (data["discount"] > 0) &
    (data["city"] == "Харьков") &
    (~data["status"].isin(["Отменен"]))
]
columns = ["order_id", "product", "discount", "total_amount"]
print(f"Data sorted by discount, city, status: \n {data_with_discount_from_city[columns]}")


# Задача 2. Поиск по дате и сумме
# 1) Найди все заказы, оформленные в марте 2026 года
# 2) Итоговая сумма (total_amount) должна превышать 1000
# 3) Сколько всего таких заказов получилось
data_between_date = len(data[
                            (data["order_date"].between("2026-03-01", "2026-03-31")) &
                            (data["total_amount"] > 1000)
                            ])
print(f"Date between date and sortexd by total amount: \n {data_between_date}")



without_discount = data["unit_price"] * data["quantity"]
data["discount_money"] = without_discount - data["total_amount"]

top_row = data["discount_money"].sort_values(ascending=False).head()
print(f"top row: \n{top_row}")
data_with_the_biggest_discount_money = data.loc[top_row.index]
columns = ["order_id", "product", "discount", "discount_money", "total_amount"]

print(f"data: \n{data_with_the_biggest_discount_money[columns].sort_values(by = "discount_money", ascending=False).head()}")





categorization_of_inventory_and_revenue = pd.merge(orders, customers,  on="customer_id", how="left", suffixes=("_inv", "_revenue"))

choices = ["High", "Mid", "Low"]


categorization_of_inventory_and_revenue["order_tier"] = np.where(
    categorization_of_inventory_and_revenue["total_amount"] >= 15000, "High",
    np.where(
        categorization_of_inventory_and_revenue["total_amount"] >= 5000, "Mid", "Low")
)
sorted_categorization_of_inventory_and_revenue = categorization_of_inventory_and_revenue.groupby("order_tier").agg(
    total_amount_sum=("total_amount", "sum"),
    avg_amount=("total_amount", "mean"),
).sort_values(by="total_amount_sum", ascending=False)

print(f"sorted_categorization_of_inventory_and_revenue: \n{sorted_categorization_of_inventory_and_revenue.loc[choices]}")



filtered_orders_by_status = data[(
    data["status"] != "Отменен"
)]

numpy_arr = filtered_orders_by_status[["unit_price", "quantity", "total_amount"]].to_numpy()
print(f"columns: \n{filtered_orders_by_status.columns}")
expected = filtered_orders_by_status["unit_price"] * filtered_orders_by_status["quantity"]
diff = np.abs(numpy_arr[:, 2] - expected)
print(f"diff: \n{diff[:10]}")
indices = np.where(diff > 0)[0]
print(f"Indices of rows with mismatched values: \n{indices[:10]}")
print(f"Rows with mismatched values: \n{filtered_orders_by_status.iloc[indices[:10]]}")



order_sorted_by_status = data[~data["status"].isin(["Отменен"])]


filtered_order_sorted_by_status = order_sorted_by_status.groupby(
    by=[order_sorted_by_status["city"], order_sorted_by_status["category"]]).agg(
    total_amount_sum=("total_amount", "sum")
).unstack(fill_value=0)


print(f"filtered_order_sorted_by_status: \n{filtered_order_sorted_by_status.head()}")
mat = filtered_order_sorted_by_status.to_numpy()
print(f"mat: \n{mat[:10]}")

city_totals = np.sum(mat, axis=1, keepdims=True)
safe_cities= np.where(city_totals > 0, city_totals, 1)
mat_filtered = {
    "sum_of_every_city": np.sum(mat, axis=1),
    "sum_of_every_category": np.sum(mat, axis=0),
    "top_city_idx": int(np.argmax(np.sum(mat, axis=1))),
    "nominal_matrix": np.where(city_totals > 0, mat / safe_cities, 0.0),
}
print(f"mat_filtered:\n{mat_filtered}")