from pathlib import Path
import pandas as pd

csv_path = Path(__file__).parent / "orders.csv"
data = pd.read_csv(csv_path)

accessories_high_amount = data[
    (data["total_amount"] > 150) &
    (data["category"] == "Аксессуары")
]
print(f"Accessories with total_amount > 150:\n{accessories_high_amount}")

sorted_data_by_products_amount_date = data[
    (data["product"] == "Смартфон")
    & (data["total_amount"] > 200)
    & (data["order_date"].between("2026-01-09", "2026-01-27"))
]
print(f"Smartphones > 200 in date range:\n{sorted_data_by_products_amount_date}")

odesa_filtered = data[
    (data["city"] == "Одесса") &
    (data["product"].str.startswith("С") | data["product"].str.endswith("н")
    )
]
columns = ["order_id", "city", "product", "total_amount"]
print(f"Products starting with 'С' or ending with 'н' from Odesa:\n{odesa_filtered[columns]}")

city_and_customer_filtered = data[
    (~data["city"].isin(["Одесса", "Львов"])) &
    (data["customer_id"].between("CUST_007", "CUST_023"))
]
print(f"Cities outside Odesa/Lviv with customer_id in range:\n{city_and_customer_filtered[['city', 'customer_id']]}")