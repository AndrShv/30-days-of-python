
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

# .head() Выводит первые 5 значений
print(data.head())
# .tail() Выводит последние 5 значений
print(data.tail())
# .info() выводит информацию о файле
print(data.info())
# .describe() выводит статистику
print(data.describe())
# .columns выводит список столбиков и их тип
print(data.columns)
# .index выводит start, stop, step об index в табличке
print(data.index)

# Считает общее количество строк (записей) в столбце "city" (результат: 100)
quantity_of_cities = len(data["city"])
print(f"Quantity of cities: {quantity_of_cities}")

# Находит и выводит массив всех уникальных городов без повторений
print(f"Unique cities:\n{data['city'].unique()}")


# Выбирает и выводит только два указанных столбца (двойные скобки нужны для передачи списка названий)
cities_products = data[['city', 'product']]
print(f"City and Products:\n{cities_products}")

# Берёт первую строку (индекс 0) и преобразует её в обычный горизонтальный список Python без названий столбцов
print(f"1st Line:\n{list(data.iloc[0])}")

# Выводит конкретную ячейку: 1-я строка (индекс 0) и колонка "city"
print(f"1st Line and City column:\n{data.iloc[0]['city']}")

# Делает срез и выводит первые 3 строки таблицы целиком (с индексами 0, 1 и 2)
print(f"First 3 lines:\n{data.iloc[0:3]}")