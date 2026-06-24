"""
Generates a synthetic e-commerce transactions dataset for analysis.
Run this first to create data/ecommerce_transactions.csv
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

N_ROWS = 50000
N_CUSTOMERS = 10000

categories = ["Electronics", "Fashion", "Home & Kitchen", "Beauty",
              "Sports", "Books", "Toys", "Grocery"]

category_price_range = {
    "Electronics": (500, 50000),
    "Fashion": (300, 5000),
    "Home & Kitchen": (200, 8000),
    "Beauty": (100, 2500),
    "Sports": (200, 6000),
    "Books": (100, 1500),
    "Toys": (150, 3000),
    "Grocery": (50, 1200),
}

start_date = datetime(2025, 7, 1)
end_date = datetime(2026, 3, 31)
date_range_days = (end_date - start_date).days

customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, N_CUSTOMERS + 1)]

rows = []
for i in range(N_ROWS):
    customer_id = np.random.choice(customer_ids)
    category = np.random.choice(categories, p=[0.22, 0.20, 0.13, 0.12, 0.10, 0.08, 0.08, 0.07])
    low, high = category_price_range[category]
    price = round(np.random.uniform(low, high), 2)
    quantity = np.random.choice([1, 1, 1, 2, 2, 3], p=[0.5, 0.2, 0.1, 0.1, 0.07, 0.03])

    random_day = np.random.randint(0, date_range_days)
    order_date = start_date + timedelta(days=random_day)

    # Inject a Friday cart-abandonment-style spike signal: more "abandoned" flags on Fridays
    is_friday = order_date.weekday() == 4
    abandoned_prob = 0.35 if is_friday else 0.18
    order_status = np.random.choice(
        ["Completed", "Abandoned", "Returned"],
        p=[1 - abandoned_prob - 0.05, abandoned_prob, 0.05]
    )

    rows.append({
        "order_id": f"ORD{100000+i}",
        "customer_id": customer_id,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "category": category,
        "unit_price": price,
        "quantity": quantity,
        "order_status": order_status,
        "revenue": round(price * quantity, 2) if order_status == "Completed" else 0,
    })

df = pd.DataFrame(rows)
df.to_csv("data/ecommerce_transactions.csv", index=False)
print(f"Generated {len(df)} rows -> data/ecommerce_transactions.csv")
