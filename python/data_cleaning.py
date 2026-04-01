import pandas as pd

# Load datasets
orders = pd.read_csv("../data/raw/olist_orders_dataset.csv")
order_items = pd.read_csv("../data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("../data/raw/olist_products_dataset.csv")
customers = pd.read_csv("../data/raw/olist_customers_dataset.csv")

# Initial data exploration
print("Orders shape:", orders.shape)
print("Order Items shape:", order_items.shape)
print("Products shape:", products.shape)
print("Customers shape:", customers.shape)

# Check for missing values and data types
print(orders.head())
print(orders.info())
print(orders.isnull().sum())

print(order_items.head())
print(order_items.info())
print(order_items.isnull().sum())

print(products.head())
print(products.info())
print(products.isnull().sum())

print(customers.head())
print(customers.info())
print(customers.isnull().sum())

# Convert date columns to datetime format
order_date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in order_date_cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Convert shipping_limit_date in order_items to datetime
order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

# Convert customer_zip_code_prefix to string
customers["customer_zip_code_prefix"] = customers["customer_zip_code_prefix"].astype(str)

# Check for duplicates
print("Duplicate order_id in orders:", orders["order_id"].duplicated().sum())
print(
    "Duplicate order_id + order_item_id in order_items:",
    order_items.duplicated(subset=["order_id", "order_item_id"]).sum()
)

# Check invalid price values in order_items
print("Rows with price <= 0:", (order_items["price"] <= 0).sum())
print("Rows with freight_value < 0:", (order_items["freight_value"] < 0).sum())

# Check missing delivery dates by order status
missing_delivery = orders[orders["order_delivered_customer_date"].isna()]
print("\nMissing delivered customer date by order status:")
print(missing_delivery["order_status"].value_counts())

# Confirm data types after conversion
print("\nOrders dtypes after conversion:")
print(orders[order_date_cols].dtypes)

print("\nCustomers ZIP dtype:")
print(customers["customer_zip_code_prefix"].dtype)

# Save cleaned datasets
orders.to_csv("../data/processed/orders_cleaned.csv", index=False)
order_items.to_csv("../data/processed/order_items_cleaned.csv", index=False)
products.to_csv("../data/processed/products_cleaned.csv", index=False)
customers.to_csv("../data/processed/customers_cleaned.csv", index=False)

print("\nCleaned files saved to data/processed/")

# Create a new column to indicate if the order was delivered
orders["is_delivered"] = orders["order_delivered_customer_date"].notna()

# Create a new column to calculate the delivery gap in days
orders["delivery_gap"] = (
    orders["order_delivered_customer_date"] -
    orders["order_estimated_delivery_date"]
).dt.days

# Create a new column to categorize delivery status
orders["delivery_status"] = "Other"

orders.loc[orders["order_status"] == "delivered", "delivery_status"] = "Delivered"
orders.loc[orders["order_status"] == "canceled", "delivery_status"] = "Canceled"
orders.loc[orders["order_status"] == "shipped", "delivery_status"] = "In Transit"
orders.loc[orders["order_status"] == "processing", "delivery_status"] = "Processing"

products["product_category_name"] = products["product_category_name"].fillna("unknown")

# Drop rows with missing values in critical product dimensions
products.dropna(
    subset=[
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ],
    inplace=True
)

# Save the updated datasets with new columns
orders.to_csv("../data/processed/orders_cleaned.csv", index=False)
order_items.to_csv("../data/processed/order_items_cleaned.csv", index=False)
products.to_csv("../data/processed/products_cleaned.csv", index=False)
customers.to_csv("../data/processed/customers_cleaned.csv", index=False)

print(products.isnull().sum())
print("Products shape after cleaning:", products.shape)

# Load reviews dataset
reviews = pd.read_csv("../data/raw/olist_order_reviews_dataset.csv")

# Check for duplicates in reviews
reviews.drop_duplicates(inplace=True)

# Save cleaned reviews dataset
reviews.to_csv("../data/processed/reviews_cleaned.csv", index=False)