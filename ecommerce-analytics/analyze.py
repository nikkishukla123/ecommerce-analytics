"""
E-Commerce Customer Behavior Analytics Dashboard
--------------------------------------------------
- Cleans raw transaction data
- Analyzes revenue by category & seasonal trends
- Performs RFM (Recency, Frequency, Monetary) customer segmentation
- Flags day-of-week cart abandonment patterns
- Saves charts to outputs/
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

sns.set_style("whitegrid")
os.makedirs("outputs", exist_ok=True)

# ---------- 1. Load & clean ----------
df = pd.read_csv("data/ecommerce_transactions.csv", parse_dates=["order_date"])
before = len(df)
df = df.drop_duplicates(subset="order_id")
df = df.dropna(subset=["customer_id", "order_date", "category"])
print(f"Cleaned dataset: removed {before - len(df)} duplicate/invalid rows, {len(df)} rows remain")

df["weekday"] = df["order_date"].dt.day_name()
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# ---------- 2. Revenue by category ----------
revenue_by_category = (
    df[df.order_status == "Completed"]
    .groupby("category")["revenue"].sum()
    .sort_values(ascending=False)
)
print("\nTop revenue-driving categories:")
print(revenue_by_category)

plt.figure(figsize=(8, 5))
sns.barplot(x=revenue_by_category.values, y=revenue_by_category.index, palette="viridis")
plt.title("Revenue by Product Category")
plt.xlabel("Total Revenue (₹)")
plt.tight_layout()
plt.savefig("outputs/revenue_by_category.png", dpi=150)
plt.close()

# ---------- 3. Seasonal / monthly trend ----------
monthly_revenue = df[df.order_status == "Completed"].groupby("month")["revenue"].sum()

plt.figure(figsize=(9, 5))
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue Trend")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_revenue_trend.png", dpi=150)
plt.close()

# ---------- 4. Cart abandonment by weekday ----------
abandon_rate = (
    df.groupby("weekday")["order_status"]
    .apply(lambda s: (s == "Abandoned").mean() * 100)
    .reindex(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
)
print("\nCart abandonment rate by weekday (%):")
print(abandon_rate.round(2))

plt.figure(figsize=(8, 5))
sns.barplot(x=abandon_rate.index, y=abandon_rate.values, palette="rocket")
plt.title("Cart Abandonment Rate by Weekday")
plt.ylabel("Abandonment Rate (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("outputs/abandonment_by_weekday.png", dpi=150)
plt.close()

friday_spike = abandon_rate["Friday"] - abandon_rate.drop("Friday").mean()
print(f"\nFriday abandonment is {friday_spike:.1f} percentage points above the weekly average.")

# ---------- 5. RFM Segmentation ----------
snapshot_date = df["order_date"].max() + pd.Timedelta(days=1)
completed = df[df.order_status == "Completed"]

rfm = completed.groupby("customer_id").agg(
    Recency=("order_date", lambda x: (snapshot_date - x.max()).days),
    Frequency=("order_id", "count"),
    Monetary=("revenue", "sum"),
).reset_index()

rfm["R_score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M_score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4]).astype(int)
rfm["RFM_total"] = rfm["R_score"] + rfm["F_score"] + rfm["M_score"]

def tier(score):
    if score >= 10:
        return "Champions"
    elif score >= 8:
        return "Loyal Customers"
    elif score >= 5:
        return "At Risk"
    else:
        return "Dormant"

rfm["Segment"] = rfm["RFM_total"].apply(tier)
print("\nCustomer segment distribution:")
print(rfm["Segment"].value_counts())

rfm.to_csv("outputs/rfm_segments.csv", index=False)

plt.figure(figsize=(7, 5))
rfm["Segment"].value_counts().plot(kind="bar", color=sns.color_palette("Set2"))
plt.title("Customer Segments (RFM Analysis)")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("outputs/customer_segments.png", dpi=150)
plt.close()

print("\nAll charts saved to outputs/. Done.")
