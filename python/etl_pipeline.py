import pandas as pd
from sqlalchemy import create_engine, text

# -----------------------------
# 1. MySQL connection
# -----------------------------
username = "root"
password = "Mulugeta%401322"
host = "localhost"
port = "3307"
database = "olist_intelligence"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
)

print("Connected to MySQL successfully.")

# -----------------------------
# 2. Load cleaned datasets
# -----------------------------
orders = pd.read_csv("../data/processed/orders_cleaned.csv")

# Remove EDA-only columns
columns_to_drop = ["is_delivered", "delivery_gap", "delivery_status"]
orders = orders.drop(columns=[col for col in columns_to_drop if col in orders.columns])

order_items = pd.read_csv("../data/processed/order_items_cleaned.csv")
products = pd.read_csv("../data/processed/products_cleaned.csv")
customers = pd.read_csv("../data/processed/customers_cleaned.csv")
reviews = pd.read_csv("../data/processed/reviews_cleaned.csv")

payments = pd.read_csv("../data/raw/olist_order_payments_dataset.csv")
sellers = pd.read_csv("../data/raw/olist_sellers_dataset.csv")
geolocation = pd.read_csv("../data/raw/olist_geolocation_dataset.csv")
category_translation = pd.read_csv("../data/raw/product_category_name_translation.csv")


# Keep only order_items where product_id exists in products
order_items = order_items[
    order_items["product_id"].isin(products["product_id"]) &
    order_items["seller_id"].isin(sellers["seller_id"])
]

print(f"Order items after filtering: {len(order_items)}")

# -----------------------------
# 3. Convert datetime columns
# -----------------------------
order_date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in order_date_cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"], errors="coerce"
)

review_date_cols = [
    "review_creation_date",
    "review_answer_timestamp"
]

for col in review_date_cols:
    if col in reviews.columns:
        reviews[col] = pd.to_datetime(reviews[col], errors="coerce")

# -----------------------------
# 4. Load data into MySQL
# -----------------------------
customers.to_sql("customers", con=engine, if_exists="append", index=False)
products.to_sql("products", con=engine, if_exists="append", index=False)
sellers.to_sql("sellers", con=engine, if_exists="append", index=False)
orders.to_sql("orders", con=engine, if_exists="append", index=False)
order_items.to_sql("order_items", con=engine, if_exists="append", index=False)
payments.to_sql("order_payments", con=engine, if_exists="append", index=False)
reviews.to_sql("order_reviews", con=engine, if_exists="append", index=False)
geolocation.to_sql("geolocation", con=engine, if_exists="append", index=False)
category_translation.to_sql(
    "product_category_translation",
    con=engine,
    if_exists="append",
    index=False
)

print("All data loaded successfully.")

# -----------------------------
# 5. Simple validation
# -----------------------------
with engine.connect() as conn:
    orders_count = conn.execute(text("SELECT COUNT(*) FROM orders")).scalar()
    customers_count = conn.execute(text("SELECT COUNT(*) FROM customers")).scalar()

print("\nValidation:")
print(f"Orders rows in Python: {len(orders)}")
print(f"Orders rows in MySQL:  {orders_count}")
print(f"Customers rows in Python: {len(customers)}")
print(f"Customers rows in MySQL:  {customers_count}")

engine.dispose()
print("\nConnection closed.")