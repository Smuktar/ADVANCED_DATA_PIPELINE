import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned datasets
orders = pd.read_csv("../data/processed/orders_cleaned.csv")
order_items = pd.read_csv("../data/processed/order_items_cleaned.csv")
products = pd.read_csv("../data/processed/products_cleaned.csv")
reviews = pd.read_csv("../data/processed/reviews_cleaned.csv")

# Convert date columns to datetime format
date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Chart 1: Monthly Revenue (Sales Velocity)
# Merge orders + order_items
merged = order_items.merge(orders, on="order_id")

# Create month column
merged["month"] = merged["order_purchase_timestamp"].dt.to_period("M").astype(str)

# Revenue per month
monthly_revenue = merged.groupby("month")["price"].sum()

# Plot
plt.figure(figsize=(12, 6))
monthly_revenue.plot()

plt.title("Monthly Revenue (Sales Velocity)")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../visuals/monthly_revenue.png")
plt.show()



# Chart 2: Delivery Gap (Actual - Estimated)
orders["delivery_gap"] = (
    orders["order_delivered_customer_date"] -
    orders["order_estimated_delivery_date"]
).dt.days

delivery_gap = orders["delivery_gap"].dropna()

plt.figure(figsize=(8, 6))
plt.hist(delivery_gap, bins=30)

plt.title("Delivery Gap (Actual - Estimated)")
plt.xlabel("Days")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("../visuals/delivery_gap_histogram.png")
plt.show()


# Chart 3: Top Product Categories by Order Volume
# Merge order_items + products
merged_cat = order_items.merge(products, on="product_id")

top_categories = (
    merged_cat["product_category_name"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10, 6))
top_categories.plot(kind="barh")

plt.title("Top 10 Product Categories by Order Volume")
plt.xlabel("Number of Orders")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig("../visuals/top_categories.png")
plt.show()

# Chart 4: Average Review Score by Product Category
# Merge everything
merged_full = order_items.merge(products, on="product_id") \
    .merge(orders, on="order_id") \
    .merge(reviews, on="order_id")

review_by_category = (
    merged_full.groupby("product_category_name")["review_score"]
    .mean()
    .sort_values()
    .head(10)
)

plt.figure(figsize=(10, 6))
review_by_category.plot(kind="barh")

plt.title("Lowest Rated Categories")
plt.xlabel("Average Review Score")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig("../visuals/low_rated_categories.png")
plt.show()