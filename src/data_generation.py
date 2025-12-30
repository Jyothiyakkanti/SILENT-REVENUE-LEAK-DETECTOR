import pandas as pd
import random
from datetime import datetime, timedelta

# number of orders
TOTAL_ORDERS = 300

orders = []
start_date = datetime(2024, 1, 1)

for i in range(1, TOTAL_ORDERS + 1):
    order = {
        "order_id": i,
        "user_id": random.randint(1, 100),
        "order_value": random.randint(300, 5000),
        "payment_status": random.choices(
            ["Success", "Failed"],
            weights=[85, 15]
        )[0],
        "order_date": start_date + timedelta(days=random.randint(0, 30))
    }
    orders.append(order)

df = pd.DataFrame(orders)
df.to_csv("data/transactions.csv", index=False)
print("transactions.csv created successfully")

