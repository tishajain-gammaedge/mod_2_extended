End-to-End Data Warehousing Project – Summary
We built a small E-commerce Data Warehouse using PostgreSQL, starting from scratch. The main objective was to understand how transactional data is transformed into structured analytical data that businesses can use for reporting and decision-making.
1. Understanding the Source Database (OLTP)
We started by creating an OLTP database called ecommerce_oltp.

This database represents a typical e-commerce application where day-to-day business transactions take place.

We created five tables:
- Customers: Stores customer information.
- Products: Stores product details, categories, brands, and current prices.
- Orders: Stores customer orders and their statuses.
- Order Items: Stores individual products purchased in each order, including purchase-time prices, quantities, and discounts.
- Payments: Stores payment transactions and their statuses.
We inserted sample records into these tables and verified the relationships between them.

The key idea: OLTP databases are designed to efficiently manage everyday business transactions.
2. Understanding the Data Warehouse (OLAP)
Next, we created a separate database called ecommerce_dw.

Unlike the OLTP database, this database is designed for analytical workloads.

We decided to use a Star Schema, which consists of a central fact table connected to multiple dimension tables.

Our warehouse contains four tables:
Table	Purpose
fact_sales	Stores measurable sales information
dim_customer	Stores customer details
dim_product	Stores product details
dim_date	Stores calendar-related information
We also established the grain of our fact table: one record represents one product line within an order (one order item).

This decision determines exactly what each row in the fact table represents.
3. Understanding Keys and Relationships
We introduced the concept of surrogate keys.

In the OLTP database, customers and products have their own original identifiers. However, in the warehouse, we generated separate surrogate keys for dimension records.

For example:
- customer_id identifies the customer in the source system.
- customer_key identifies the corresponding customer record in the warehouse.
These keys help establish relationships between fact and dimension tables.

We also stored order_id directly in the fact table as a degenerate dimension because we needed to retain the order reference without creating another dimension table.
4. Connecting the Two Databases
Since PostgreSQL does not support directly querying tables across separate databases using a database-schema-table reference, we used PostgreSQL Foreign Data Wrapper (postgres_fdw).

This allowed our warehouse database to access the source tables through foreign tables.

We created a foreign server, configured the user mapping, and imported the required source tables into a separate schema.

This established a connection between our OLTP database and data warehouse without manually copying the source tables.
5. Performing the ETL Process
This was the most important practical part of our project.

ETL stands for:
- Extract: Retrieve data from the OLTP database.
- Transform: Convert the source data into the structure and format required by the warehouse.
- Load: Insert the transformed data into the warehouse tables.
We performed the initial ETL load in the following order:

A. Customer Dimension

Extracted customer information from the source database and loaded it into dim_customer, generating warehouse surrogate keys.

B. Product Dimension

Loaded product details into dim_product, keeping product identifiers from the source while generating new warehouse keys.

C. Date Dimension

Instead of simply copying dates from the source, we generated a calendar covering the period between the earliest and latest order dates.

Each date received a numeric key in YYYYMMDD format, along with attributes such as day, month, quarter, year, and day of the week.

This makes time-based analysis easier.

D. Sales Fact Table

Finally, we populated fact_sales by combining order information, order-item details, and the corresponding dimension records.

During this process:
- We connected each sale to the appropriate customer, product, and date surrogate keys.
- We retained the original order ID.
- We used the purchase-time unit price rather than the product's current price.
- We calculated the net sales amount after discounts.
- We included only completed orders, excluding pending and cancelled orders from completed sales revenue.
The final result was 12 fact records, representing 12 completed order-item records.
6. Performing Analytical Queries
After loading the warehouse, we started using it to answer business questions.

Our first analytical queries focused on:
1. Total Revenue: Calculated the overall revenue generated from completed sales.
2. Highest-Revenue Products: Identified which products contributed the most revenue.
3. Best-Performing Categories: Started analyzing revenue at the product-category level.
We successfully calculated total revenue of ₹2,96,250 and identified laptops as the highest-revenue product.

These queries demonstrate how fact and dimension tables work together to provide meaningful business insights.
Overall Architecture
OLTP – ecommerce_oltp

Customers · Products · Orders · Order Items · Payments
postgres_fdw
Source data access
ETL – Extract, Transform, Load

Data extraction · Surrogate key mapping · Transformations · Loading

OLAP – ecommerce_dw
dim_customer
dim_product
dim_date
fact_sales
Analytical SQL Queries

Revenue · Product performance · Categories · Customer analysis · Trends
Business Insights and Decision-Making
What we have learned
Through this project, we practically explored:
- OLTP vs OLAP architecture.
- Fact tables and dimension tables.
- Star schema and fact table grain.
- Natural keys vs surrogate keys.
- Degenerate dimensions.
- PostgreSQL database connectivity using FDW.
- ETL fundamentals and data transformation.
- Date dimension generation.
- Revenue calculations and analytical SQL.
Where we stand: We have completed the initial warehouse design and data loading, and started analytical querying. Incremental ETL, SCD Type 2, data quality checks, and the remaining business queries are still ahead.

The most important takeaway is that a data warehouse takes operational data, organizes it around business events and descriptive dimensions, and makes it easier to analyze historical business performance.
