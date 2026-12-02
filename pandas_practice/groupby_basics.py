from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_DIR = BASE_DIR / "csv"
data = pd.read_csv(CSV_DIR / "orders.csv")

archive_data = data[data["status"] != "Отменен"]
archive_columns = ["city", "category"]

summary_columns = ["order_date", "max_order", "avg_order_amount"]

sorted_data = archive_data.groupby(archive_columns, as_index=False).agg(
    order_date=("order_date", lambda s: list(s.dropna())),
    unique_product=("product", "nunique"),
    unique_customers=("customer_id", "nunique"),
    min_order_amount=("total_amount", "min"),
    max_order=("total_amount", "max"),
    avg_order_amount=("total_amount", "mean"),
    # имя_новой_колонки=("исходная_колонка_из_archive_data", "что_с_ней_сделать")
)
sorted_data["avg_order_amount"] = sorted_data["avg_order_amount"].round(2)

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
monthly_sales_data = data[
    (~data["status"].isin(["Отменен"]))
].copy()

monthly_sales_data["order_date"] = pd.to_datetime(monthly_sales_data["order_date"])

monthly_sales_data_summary = monthly_sales_data.groupby(
    monthly_sales_data["order_date"].dt.to_period("M")).agg(
    orders_count=("order_id", "count"),
    unique_customers=("customer_id", "nunique"),
    unique_cities=("city", "nunique"),
    total_revenue=("total_amount", "sum"),
    avg_order_price=("total_amount", "mean"),
)
monthly_sales_data_summary["avg_order_price"] = monthly_sales_data_summary["avg_order_price"].round(2)
sorted_summary = monthly_sales_data_summary.sort_values(by="total_revenue", ascending=False)
sorted_summary_columns = ["total_revenue", "avg_order_price"]
print(f"Sorted monthly_sales_data_summary: \n{sorted_summary[sorted_summary_columns]}")



week_sales_data = data[(data["status"] == "Доставлен")].copy()
week_sales_data["order_date"] = pd.to_datetime(week_sales_data["order_date"])
week_sales_data_summary = week_sales_data.groupby(
    by=week_sales_data["order_date"].dt.day_name()).agg(
    delivered_orders=("customer_id", "nunique"),
    total_qnt=("quantity", "sum"),
    total_revenue=("total_amount", "sum"),
    avg_order_price=("total_amount", "mean"),
    categories=("category", lambda s: set(s.dropna().unique())),
)
week_sales_data_summary_columns = ["total_qnt", "categories"]

sorted_week_sales_data_summary = week_sales_data_summary.sort_values(by = "delivered_orders", ascending=False)
print(f"Sorted week_sales_data_summary: \n{sorted_week_sales_data_summary[week_sales_data_summary_columns]}")
