# 🧹 Data Cleaning Log

## Overview

The raw Olist dataset was cleaned and standardized using Python (Pandas) to ensure consistency, accuracy, and readiness for analysis.

---

## Timestamp Conversion

All timestamp columns were converted to datetime format:

- order_purchase_timestamp
- order_approved_at
- order_delivered_carrier_date
- order_delivered_customer_date
- order_estimated_delivery_date

---

## Missing Value Handling

### Orders Table

- Missing delivery-related timestamps were intentionally retained
- These values represent valid business scenarios, including:
  - canceled orders
  - in-transit orders
  - unfulfilled deliveries

---

### Products Table

- 610 missing product category values → filled with `"unknown"` to preserve records
- 2 records with missing dimension data → removed due to negligible impact

---

### Feature Engineering (EDA Support)

The following derived columns were created to support exploratory analysis:

- `is_delivered`: Flag indicating whether an order was successfully delivered
- `delivery_gap`: Difference (in days) between actual and estimated delivery date
- `delivery_status`: Categorization of delivery performance (e.g., Early, Late, Delivered, Other)

These columns were used for analysis and visualization only and were excluded from the final MySQL schema to maintain a normalized database structure.

---

### Non-Critical Fields

- Missing product descriptions and metadata were retained
- These fields were not essential for logistics, revenue, or customer satisfaction analysis 

---

## Data Integrity Checks

- No duplicate `order_id` in orders table
- No duplicate `(order_id, order_item_id)` combinations in order_items
- No invalid (zero or negative) price values
- No negative freight values

---

## Outcome

The dataset is now:
- Clean and standardized
- Structurally consistent across tables
- Ready for analysis and ETL integration into MySQL