# Напоминание по pandas

## 1. Группировки и агрегации: `groupby` + `agg`

`groupby` объединяет строки по ключам, а `agg` применяет разные функции к разным колонкам.

```python
sales_by_city = data.groupby(["city", "category"])["amount"].sum()

summary = (
    data.groupby("customer_id")
    .agg(
        orders_count=("product", "count"),
        total_amount=("amount", "sum"),
        average_amount=("amount", "mean"),
        unique_products=("product", "nunique"),
        first_order=("order_date", "min"),
        last_order=("order_date", "max"),
    )
)
```

- `as_index=True` — ключи группировки становятся индексом.
- `as_index=False` — ключи остаются обычными колонками.
- `.reset_index()` возвращает уровни индекса в колонки.

```python
result = data.groupby("city", as_index=False)["amount"].sum()

result = (
    data.groupby(["city", "category"])["amount"]
    .sum()
    .reset_index()
)
```

## 2. Работа со временем: `datetime`

```python
data["order_date"] = pd.to_datetime(data["order_date"])

data["year"] = data["order_date"].dt.year
data["month"] = data["order_date"].dt.month
data["weekday"] = data["order_date"].dt.day_name()
data["month_period"] = data["order_date"].dt.to_period("M")
```

Группировка продаж по месяцам и неделям:

```python
monthly_sales = (
    data.groupby(data["order_date"].dt.to_period("M"))["amount"]
    .sum()
    .reset_index(name="total_amount")
)

weekly_sales = (
    data.groupby(data["order_date"].dt.to_period("W"))["amount"]
    .sum()
    .reset_index(name="total_amount")
)
```

## 3. Объединение таблиц: `merge`, `concat`, `join`

В реальных задачах данные часто находятся в нескольких файлах: `orders.csv`, `customers1.csv`, `products.csv`.

```python
orders_with_customers = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="left",
)
```

Варианты `how`: `inner` (только совпадения), `left` (все строки слева), `right` (все строки справа), `outer` (все строки обеих таблиц).

```python
all_orders = pd.concat([orders_january, orders_february], ignore_index=True)
combined_columns = pd.concat([df1, df2], axis=1)

result = orders.join(customers.set_index("customer_id"), on="customer_id")
```

## 4. Трансформация данных и новые признаки

### `.map()` и `.replace()`

```python
category_names = {"A": "Электроника", "B": "Одежда"}
data["category_name"] = data["category_code"].map(category_names)

data["status"] = data["status"].replace(
    {"new": "Новый", "done": "Завершён"}
)
```

### `.apply()` и `.assign()`

Используй `.apply()`, когда векторных операций недостаточно. Векторизация pandas/NumPy обычно быстрее.

```python
data["amount_with_tax"] = data["amount"].apply(lambda value: value * 1.2)

result = (
    data.assign(
        order_date=lambda df: pd.to_datetime(df["order_date"]),
        year=lambda df: df["order_date"].dt.year,
        total=lambda df: df["quantity"] * df["price"],
    )
)
```

### Сводные таблицы

```python
pivot = pd.pivot_table(
    data,
    values="amount",
    index="city",
    columns="category",
    aggfunc="sum",
    fill_value=0,
)

cross = pd.crosstab(data["city"], data["category"])
```

## 5. Надёжное чтение и сохранение файлов

Путь через `Path(__file__).parent` не зависит от текущей рабочей директории:

```python
from pathlib import Path

BASE_DIR = Path(__file__).parent
orders_path = BASE_DIR / "orders.csv"
```

Указывай типы колонок, обрабатывай пропуски и не сохраняй лишний индекс:

```python
data = pd.read_csv(
    orders_path,
    dtype={
        "customer_id": "string",
        "product": "string",
        "quantity": "Int64",
    },
    parse_dates=["order_date"],
)

data["product"] = data["product"].fillna("Неизвестный товар")
data["quantity"] = data["quantity"].fillna(0)

data.to_csv(BASE_DIR / "orders_clean.csv", index=False)
```

### Короткий чек-лист

- Преобразуй даты через `pd.to_datetime`.
- Для нескольких показателей используй `groupby(...).agg(...)`.
- Проверяй, какой `how` нужен в `merge`.
- Предпочитай векторные операции вместо построчного `.apply()`.
- Используй `index=False` при сохранении CSV.
- Для путей используй `Path`, а не относительные строки.

