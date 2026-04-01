# 📦 Automated Retail & Supply Chain Intelligence Pipeline  
### Olist Brazilian E-Commerce Case Study

## 📌 Overview

This project simulates a real-world data analytics workflow using the Olist Brazilian E-Commerce dataset (100k+ orders). The objective is to transform raw, fragmented data into a structured and analysis-ready system to evaluate logistics performance, customer satisfaction, and sales trends.

This project demonstrates an end-to-end data pipeline, combining data cleaning, relational modeling, exploratory analysis, and ETL-driven database integration to generate actionable business insights.

---

## 🚀 Project Highlights

- Built an end-to-end ETL pipeline processing 100k+ e-commerce records
- Designed and implemented a normalized relational database in MySQL (9 tables)
- Performed data cleaning, feature engineering, and validation using Python (Pandas)
- Conducted exploratory analysis to identify logistics inefficiencies and sales trends
- Enforced data integrity through foreign key constraints and validation audits
- Delivered insights on delivery performance, customer satisfaction, and category demand

---

## 🎯 Business Problem

Olist is experiencing operational challenges as it scales:

- Delivery delays impacting customer satisfaction  
- High freight costs affecting profitability  
- Lack of centralized data for decision-making  

This project addresses these issues by building a structured data pipeline and performing targeted analysis.

---

## 🛠️ Tech Stack

- **Python** (Pandas, Matplotlib)
- **MySQL** *(ETL)*
- **SQL** *(Analytical Audit)*
- **VS Code**
- **dbdiagram.io** (Data Modeling)

---

## 🧱 Data Architecture

The project uses a relational schema centered around transactional order data, linking customers, products, sellers, payments, and reviews.

![ERD](visuals/erd.png)

📄 Detailed design: [Schema Documentation](docs/schema_design.md)

---

## 🧹 Data Preparation

Raw datasets were cleaned and standardized to ensure consistency and analytical reliability.

### Key Steps:
- Converted timestamp columns to `datetime`
- Validated data integrity (no duplicates, no invalid pricing)
- Preserved business-critical missing values (e.g., canceled or in-transit orders)
- Standardized categorical fields (e.g., product categories)
- Removed negligible incomplete records (2 product rows)

📄 Full log: [Data Cleaning Details](docs/data_cleaning_log.md)

---

## 📊 Exploratory Data Analysis

EDA was performed to uncover trends in sales, delivery performance, and customer behavior.

### 📈 Sales Velocity

![Monthly Revenue](visuals/monthly_revenue.png)

- Revenue shows strong seasonality
- Peak activity observed toward end-of-year retail periods

---

### 📦 Logistics Performance

![Delivery Gap](visuals/delivery_gap_histogram.png)

- Delivery timing varies between estimated and actual dates
- Indicates potential inefficiencies in logistics operations

---

### 🏆 Category Demand

![Top Categories](visuals/top_categories.png)

- A small number of categories drive the majority of order volume

---

### ⭐ Customer Satisfaction

![Lowest Rated Categories](visuals/low_rated_categories.png)

- Some product categories consistently receive lower review scores
- Highlights areas for quality or fulfillment improvement

📄 Full analysis: [EDA Documentation](docs/eda_analysis.md)

---

## 🚀 Key Insights

- 📈 **Seasonality:** Sales peak significantly during year-end retail periods, indicating strong holiday demand cycles  
- 🚚 **Logistics Gaps:** Delivery delays vary widely, suggesting inconsistent fulfillment performance across regions  
- 🛍️ **Category Concentration:** A small number of product categories drive the majority of order volume  
- ⭐ **Customer Experience:** Certain categories consistently receive lower review scores, indicating quality or delivery issues 

---

## Phase 3: ETL Pipeline (Python → MySQL)

Built an ETL pipeline in Python using Pandas, SQLAlchemy, and PyMySQL to load cleaned Olist datasets into a relational MySQL schema.

### Key accomplishments
- Connected Python to MySQL and automated data loading for 9 tables
- Loaded cleaned data into a structured relational schema with foreign key constraints
- Resolved referential integrity issues by filtering unmatched records before loading child tables
- Verified successful load using SQL validation checks for row counts, distinct keys, orphaned records, and duplicate primary keys

### Validation Summary
- Orders loaded: 99,441
- Customers loaded: 99,441
- Order items loaded: 112,632
- Products loaded: 32,949
- Sellers loaded: 3,095
- Orphan checks: 0
- Duplicate key checks: no duplicates found