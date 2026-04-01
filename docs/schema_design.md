# 📊 Schema Design

## Overview

The data model follows a relational structure centered around the `orders` table, which connects customers, products, sellers, payments, and reviews.

### Schema Design Note

The MySQL schema strictly follows a normalized relational design.  
Derived analytical columns created during the EDA phase (e.g., delivery metrics) were intentionally excluded from the database schema to maintain data integrity and avoid redundancy.

## Key Relationships

- Customers → Orders (1-to-many)
- Orders → Order Items (1-to-many)
- Order Items → Products & Sellers
- Orders → Payments & Reviews

## Supporting Tables

- Geolocation: Provides geographic context using ZIP codes
- Product Category Translation: Maps category names to English

## ERD

![ERD](../visuals/erd.png)

## Design Rationale

The schema enables:
- Transaction-level analysis (orders & items)
- Customer behavior insights
- Product and seller performance evaluation
- Logistics and delivery analysis