# E-Commerce Customer Behavior Analytics Dashboard

Analysis of a 50,000-row e-commerce transactions dataset to uncover revenue drivers, seasonal trends, customer segments, and cart abandonment patterns.

## What this project does
- Cleans and validates raw transaction data
- Identifies top revenue-driving product categories
- Tracks monthly revenue trends
- Performs **RFM (Recency, Frequency, Monetary) analysis** to segment 10,000+ customers into 4 behavioral tiers: Champions, Loyal Customers, At Risk, Dormant
- Detects a **~17 percentage point spike in cart abandonment on Fridays** compared to the weekly average — a signal for targeted marketing/retargeting campaigns

## Tech stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter

## How to run
```bash
pip install pandas numpy matplotlib seaborn
python generate_data.py   # creates data/ecommerce_transactions.csv
python analyze.py         # runs the analysis, saves charts to outputs/
```

## Outputs
- `outputs/revenue_by_category.png` — revenue breakdown by product category
- `outputs/monthly_revenue_trend.png` — monthly revenue trend line
- `outputs/abandonment_by_weekday.png` — cart abandonment rate by day of week
- `outputs/customer_segments.png` — RFM-based customer segment distribution
- `outputs/rfm_segments.csv` — full customer-level RFM scores and segment labels

## Project structure
```
ecommerce-analytics/
├── generate_data.py     # creates the synthetic transaction dataset
├── analyze.py           # cleaning, EDA, RFM segmentation, visualizations
├── data/                # raw dataset (generated)
├── outputs/             # charts and processed CSVs
└── README.md
```
