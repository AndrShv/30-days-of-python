from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

accessories_high_amount = data[
    (data["total_amount"] > 150) &
    (data["category"] == "Аксессуары")
]
categories_high_amount = ["total_amount", "category"]
print(f"Accessories with total_amount > 150:\n{accessories_high_amount[categories_high_amount]}")

sorted_data_by_products_amount_date = data[
    (data["product"] == "Смартфон") &
    (data["total_amount"] > 200) &
    (data["order_date"].between("2026-01-09", "2026-01-27"))
]
product_amount_date_columns = ["product", "total_amount", "order_date"]
print(f"Smartphones > 200 in date range:\n{sorted_data_by_products_amount_date[product_amount_date_columns]}")



odesa_filtered = data[
    (data["city"] == "Одесса") &
    (data["product"].str.startswith("С")
    )
]
city_product_columns = ["city", "product"]
print(f"Products starting with 'С' from Odesa:\n{odesa_filtered[city_product_columns]}")



city_and_customer_filtered = data[
    (~data["city"].isin(["Одесса", "Львов"])) &
    (data["customer_id"].between("CUST_007", "CUST_023"))
]
city_customer_columns = ["city", "customer_id"]
print(f"Cities outside Odesa/Lviv with customer_id in range:\n{city_and_customer_filtered[city_customer_columns]}")