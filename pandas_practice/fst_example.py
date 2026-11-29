from os import rename

import pandas as pd
import random
new_data_frame = pd.DataFrame()

data = pd.read_csv('orders.csv')

# .head() Выводит первые 5 значений
print(data.head())
# .tail() Выводит последние 5 значений
print(data.tail())
# .info() выводит информацию о файле
print(data.info())
# .describe() выводит статиску
print(data.describe())
# .columns выводит список столбиков и их тип
print(data.columns)
# .index выодит start, stop, step о index в табличке
print(data.index)

# Считает общее количество строк (записей) в столбце "city" (результат: 100)
print(len(data["city"]))

# Находит и выводит массив всех уникальных городов без повторений
print(f"Unique cities: \n {data['city'].unique()}")

# Выбирает и выводит только два указанных столбца (двойные скобки нужны для передачи списка названий)
print(f"City and Products: \n {data[['city', 'product']]}")

# Берет первую строку (индекс 0) и преобразует её в обычный горизонтальный список Python без названий столбцов
print(f"1st Line: \n{list(data.iloc[0])}")

# Выводит конкретную ячейку: 1-я строка (индекс 0) и 4-й столбец по счёту (индекс 3 — город)
print(f"1st Line and 4th column: \n{data.iloc}")
print(f"1st Line and City(4th) column: \n{data.iloc[0]["city"]}")

# Делает срез и выводит первые 3 строки таблицы целиком (с индексами 0, 1 и 2)
print(f"First 3 lines: \n{data.iloc[0:3]}")

print(f"Accessories with Discount > 150: \n{data[(data['total_amount'] > 150) & (data['category'] == 'Аксессуары')]}")
print(f"Products with total_amount > 200 and order_date between 2026-01-09 and 2026-01-27:\n {
data[
    (data["product"] == "Смартфон") &
    (data["total_amount"] > 200) &
    (data["order_date"].between("2026-01-09", "2026-01-27"))
    ]}")

print(f"Products starts with 'Т' and ends with 'н' from Odesa: \n {
data[
    (data["city"] == "Одесса") &
    (data["product"]).str.startswith("С") | (data["product"]).str.endswith("н")

    ]}")
print(f"Products in Odesa/Lviv and customers_id between 007 and 0233: \n{
data[
    (data["city"].isin(["Одесса", "Львов"])) &
    (data["customer_id"].between("CUST_007", "CUST_023"))
    ]}")
# Знак '~ перед аргментом значит все кроме того что в .isin(...)'
print(f"Products not delivered: \n{
data[~data["status"].isin(["Доставлен"])]
}")


print(f"Data before the alteration with customer_id 'CUST_XXX' and with city 'Львов': \n {
data[
    (data["customer_id"] == "CUST_008")  &
    (data["city"] == "Львов") 
]
}")
filtered_data_by_status_and_customerId = data.loc[
    (data["customer_id"] == "CUST_008") &
    (data["city"] == "Львов") &
    (data["status"] == "Доставлен"), "status"] = "В пути"
print(f"Data after the alteration of product with customer_id 'CUST_XXX':\n {
data[
    (data["customer_id"] == "CUST_008") &
    (data["city"] == "Львов") 
]
}")


print(f"Data before the alteration with customer_id 'CUST_XXX' and with product 'Наушники': \n {
data[
    (data["customer_id"] == "CUST_008")  &
    (data["city"] == "Львов") 
]
}")
changed_data_by_customer_id = data.loc[
    (data["customer_id"] == "CUST_011") &
    (data["product"] == "Наушники"), "product"] = "Телевизор"
print(f"Data after the alteration with customer_id 'CUST_XXX' and with product 'Наушники': \n {
data[
    (data["customer_id"] == "CUST_011")  &
    (data["product"] == "Телевизор") 
]
}")

# Удаляет строку с номером Х
print(f"drop a data with row X: \n {data.drop(3)}")

# Удаляет все что содержит null/na
print(data.dropna())


# Удаляет повторные заказы одного и того же товара одним и тем же клиентом
print(f"Dropping the duplicates: \n{data.drop_duplicates(subset=["customer_id", "product"])}")


print(f"Filling all order_id are null: \n {data.fillna(
    {"order_id": random.randint(1000, 1101)}
)}")


print(f"Renamed column: \n {data.rename(columns={"total_amount" : "price"})}")

print(data.groupby("customer_id")["product"].count().sort_values(ascending=False).to_dict())
