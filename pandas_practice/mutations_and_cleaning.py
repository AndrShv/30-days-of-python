from pathlib import Path
import random
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

print(
    "Data before alteration with customer_id 'CUST_008' and city 'Львov':\n",
    data[(data["customer_id"] == "CUST_008") & (data["city"] == "Львov")],
)

data.loc[
    (data["customer_id"] == "CUST_008") &
    (data["city"] == "Львov") &
    (data["status"] == "Доставлен"), "status",] = "В пути"

print(
    "Data after alteration of status for 'CUST_008' in 'Льvov':\n",
    data[(data["customer_id"] == "CUST_008") & (data["city"] == "Льvov")],
)

data.loc[
    (data["customer_id"] == "CUST_011") &
    (data["product"] == "Наушники"), "product",] = "Телевизор"

print(
    "Data after alteration of product for 'CUST_011':\n",
    data[(data["customer_id"] == "CUST_011") & (data["product"] == "Телевизор")],
)

# Удаляет строку с индексом 3
print(f"Drop row with index 3:\n{data.drop(3)}")

# Удаляет строки с null/NaN
print(f"Drop rows with NA:\n{data.dropna()}")

# Удаляет повторные заказы одного и того же товара одним и тем же клиентом
print(f"Dropping duplicates:\n{data.drop_duplicates(subset=['customer_id', 'product'])}")

# Заполняет пропуски в order_id (вызовется один раз для текущего DataFrame)
print(f"Filling null order_id:\n{data.fillna({'order_id': random.randint(1000, 1101)})}")

# Переименовывает колонку total_amount в price
print(f"Renamed column:\n{data.rename(columns={'total_amount': 'price'})}")