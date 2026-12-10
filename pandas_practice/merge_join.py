
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
orders = pd.read_csv(CSV_DIR / "orders1.csv")
customers = pd.read_csv(CSV_DIR / "customers1.csv")
products = pd.read_csv(CSV_DIR / "products1.csv")

left_merged = pd.merge(orders, customers, on="customer_id", how="left", suffixes=("_order", "_customer"))
inner_merged = pd.merge(orders, customers, on="customer_id", how="inner", suffixes=("_order", "_customer"))



print("Строк в orders:", len(orders))
print("Строк при left join с customers:", len(left_merged))
print("Строк при inner join с customers:", len(inner_merged))

print("Columns в customers:", customers.columns.tolist())
print("Columns в orders:", orders.columns.tolist())
print("Columns в products:", products.columns.tolist())


print("Columns in left_merged:", left_merged.columns.tolist())
print("Columns in inner_merged:", inner_merged.columns.tolist())


# "on = "xxx" - объединение по колонке "ххх" в обеих таблицах
merged_orders_customers = pd.merge(orders, customers, on="customer_id", how="left", suffixes=("_order", "_customer"))

merged_orders_customers_products = pd.merge(merged_orders_customers, products, on="product_id", how="left", suffixes=("", "_product"))

print(f"len: {len(merged_orders_customers_products)} & and {len(merged_orders_customers)}")
columns = ["order_id", "full_name", "segment", "product_name", "category", "city_order", "city_customer", "total_amount"]


print(f"Columns in merged_orders_customers_products: \n{merged_orders_customers_products.columns.tolist()}")
print(f"Columns in merged_orders_customers: \n{merged_orders_customers.columns.tolist()}")


print(f"Columns in merged_orders_customers_products: \n{merged_orders_customers_products[columns].head(10)}")



inner_orders_customers = pd.merge(orders, customers, on="customer_id", how="inner", suffixes=("_order", "_customer"))
inner_product_orders_customers = pd.merge(inner_orders_customers, products, on="product_id", how="inner", suffixes=("", "_product"))
print(f"{len(merged_orders_customers_products)} & {len(inner_product_orders_customers)}")
filtered_merged_orders_customers_products = merged_orders_customers_products[
    (merged_orders_customers_products["full_name"].isna() |
     merged_orders_customers_products["product_name"].isna()
)]
print(f"Filtered merged_orders_customers_products with NaN values:\n{filtered_merged_orders_customers_products[columns]}")




all_orders = pd.concat([orders[0:5], orders[5:10]],
                       keys = ["batch_1", "batch_2"],
                       names = ["source_batch", "row_idx"],
                       ignore_index=False)
print("Строк после concat по строкам:", len(all_orders))
print(all_orders[["order_id", "order_date", "total_amount"]].head(10))
fst_part = all_orders.loc["batch_1"]
print(f"batch_1:\n{fst_part[["order_id", "order_date", "total_amount"]]}")