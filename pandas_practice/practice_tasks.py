import pandas as pd

data = pd.read_csv('orders.csv')


data_with_discount_from_city = data[
    (data["discount"] > 0) &
    (data["city"] == "Харьков") &
    (~data["status"].isin(["Отменен"]))
]
columns = ["order_id", "product", "discount", "total_amount"]
print(f"Data sorted by discount, city, status: \n {data_with_discount_from_city[columns]}")


data_between_date = len(data[
                            (data["order_date"].between("2026-03-01", "2026-03-31")) &
                            (data["total_amount"] > 1000)
                            ])
print(f"Date between date and sorted by total amount: \n {data_between_date}")
