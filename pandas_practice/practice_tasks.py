from pathlib import Path

import pandas as pd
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

