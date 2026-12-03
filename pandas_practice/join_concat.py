from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
orders = pd.read_csv(CSV_DIR / "orders1.csv")
customers = pd.read_csv(CSV_DIR / "customers1.csv")
# -- pd.concat() — склеивает готовые блоки/таблицы (вниз по строкам или вбок по колонкам)
#    и через keys/names умеет подписывать происхождение блоков.
orders_base = orders[["order_id", "status", "quantity"]]
orders_money = orders[["unit_price", "total_amount"]]

side_orders = pd.concat(
    [orders_base, orders_money],
    axis=1,
    keys=["order_info", "pricing"],
    names=["section", "field"],
)

print(side_orders.head(3))

# Достаём только блок столбцов "pricing" для всех строк
pricing_only = side_orders["pricing"]
print(f"\nOnly pricing:\n{pricing_only.head(3)}")



# -- .join() — соединяет две таблицы по ключу (чаще всего через set_index(...) справа и on="..." слева),
#    а при конфликте имён колонок использует lsuffix и rsuffix.
customers_idx = customers.set_index("customer_id")

joined_orders = orders.join(
    customers_idx,
    on="customer_id",
    how="left",
    suffixes=("_order", "_customer"),
)

# Посмотрим на строки, где клиент есть (начиная с индекса 0)
print(joined_orders[["order_id", "customer_id", "full_name", "segment", "city_order", "city_customer"]].head(5))

# И отдельно проверим строку без совпадения по customer_id (CUST_008)
missing_customer = joined_orders[joined_orders["full_name"].isna()]
print(f"\nWithout customer match:\n{missing_customer[['order_id', 'customer_id', 'total_amount']]}")




new_customers_idx = customers.set_index("customer_id")
new_joined_orders = orders.join(
    new_customers_idx,
    on="customer_id",
    how="left",
    suffixes=("_order", "_customer"),
)

filter_joined_orders = new_joined_orders[
    (new_joined_orders["full_name"].isna()) & (new_joined_orders["city_customer"] != new_joined_orders["city_order"])
]
print(f"Filtered joined orders:\n{filter_joined_orders.head(5)}")



fst_order_part = orders[0:5]
snd_order_part = orders[5:10]
summary_order_columns =  ["order_id", "status", "total_amount"]


divided_orders  = pd.concat(
    objs = [fst_order_part, snd_order_part],
    keys = ["first_half", "second_half"],
    names=["parts", "orig_index"],
)

# .loc[строки, столбцы]:
# 1) df.loc[x] -> поиск по строкам.
# 2) df.loc[:, y] -> поиск по столбцам.
# 3) df.loc[x, y] -> поиск по строкам и столбцам.
# 4) df.loc[x, :] -> поиск по строкам и всем столбцам.
print(f"First half of orders:\n{divided_orders.loc["first_half"]}")
print(f"Second half of orders:\n{divided_orders.loc["second_half"]}")
print(f"First half of orders with selected columns:\n{divided_orders.loc['first_half', summary_order_columns]}")
print(f"Second half of orders with selected columns:\n{divided_orders.loc['second_half', summary_order_columns]}")


