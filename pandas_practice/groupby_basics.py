from pathlib import Path
import pandas as pd

csv_path = Path(__file__).parent / "orders.csv"
data = pd.read_csv(csv_path)

orders_per_customer = (
    data.groupby("customer_id")["product"]
    .count()
    .sort_values(ascending=False)
    .to_dict()
)
print(orders_per_customer)

archive_data = data[data["status"] != "Отменен"]
archive_columns = ["city", "category"]

summary_columns = ["city", "category", "max_order", "avg_order_amount"]

sorted_data = archive_data.groupby(archive_columns, as_index=False).agg(
    order_date=("order_date", "count"),
    unique_product=("product", "nunique"),
    unique_customers=("customer_id", "nunique"),
    min_order_amount=("total_amount", "min"),
    max_order=("total_amount", "max"),
    avg_order_amount=("total_amount", "mean"),
    # имя_новой_колонки=("исходная_колонка_из_archive_data", "что_с_ней_сделать")
)

summary = sorted_data.sort_values(by=["avg_order_amount", "category"], ascending=False).head(10)
print(summary[summary_columns])

delivered_data = data[data["status"] == "Доставлен"]
sorted_delivered_data = delivered_data.groupby("customer_id").agg(
    unique_cities=("city", lambda s: sorted(s.dropna().unique())),
    products=("product", lambda p: sorted(p.dropna().unique())),
    cities_count=("city", "count"),
    total_qty=("quantity", "sum"),
    avg_amount=("total_amount", "mean")
)
output_data = sorted_delivered_data.sort_values(by="avg_amount", ascending=False).head(10)
print(f"\n{output_data[["products", "unique_cities"]]}")




active_orders = data[data["status"] != "Отменен"].copy()
active_orders["order_date"] = pd.to_datetime(active_orders["order_date"])

# Группировка по месяцам
monthly_sales = (active_orders.groupby(active_orders["order_date"].dt.to_period("M"), as_index=False).agg(
        orders_count=("order_id", "count"),
        total_qty=("quantity", "sum"),
        total_revenue=("total_amount", "sum"),
        avg_order=("total_amount", "mean"),
    )
)
monthly_sales["avg_order"] = monthly_sales["avg_order"].round(2)
print("Продажи по месяцам:\n", monthly_sales)

# Группировка по неделям (понедельник-воскресенье)
weekly_sales = (active_orders.groupby(active_orders["order_date"].dt.to_period("W"), as_index=False).agg(
        orders_count=("order_id", "count"),
        total_revenue=("total_amount", "sum"),
    )
)
print("\nПродажи по неделям:\n", weekly_sales.head(10))


# "D" - day, "M" - month, "W" - week, "Q" - quarter, "Y" - year