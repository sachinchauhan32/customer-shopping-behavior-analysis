# Customer Shopping Behavior Analysis

An end-to-end data analytics project that analyzes customer shopping behavior to uncover purchasing patterns, customer segments, product preferences, discount impact, and subscription behavior.

## Business Problem

A retail company wants to better understand customer shopping behavior to improve sales, customer satisfaction, and long-term customer loyalty.

The project answers the following business question:

> How can the company leverage consumer shopping data to identify trends, improve customer engagement, and optimize marketing and product strategies?

## Project Workflow

Raw Data
→ Python & Pandas
→ Data Cleaning & Feature Engineering
→ PostgreSQL
→ Business Analysis
→ Power BI
→ Insights & Recommendations

## Dataset Overview

- Records: 3,900
- Features: 18
- Missing values: 37 in Review Rating
- Customer demographics
- Product and purchase information
- Shopping behavior
- Discount and promotional information
- Shipping and review information

## Tools & Technologies

- Python
- Pandas
- PostgreSQL
- SQL
- Microsoft Power BI
- CSV

## 1. Data Preparation & Analysis Using Python

Python and Pandas were used to prepare the raw dataset for analysis.

### Key Steps

- Loaded the raw dataset using Pandas
- Explored the dataset using `info()` and `describe()`
- Checked and handled missing values
- Imputed missing Review Rating values using category-level median ratings
- Standardized column names using snake_case
- Created customer age groups
- Created purchase frequency features
- Checked data consistency and redundancy
- Removed the redundant promo code field
- Loaded the cleaned data into PostgreSQL

## 2. Business Analysis Using PostgreSQL

SQL was used to answer key business questions, including:

- Revenue by gender
- High-spending customers using discounts
- Top-rated products
- Standard vs Express shipping performance
- Subscribers vs non-subscribers
- Products highly dependent on discounts
- Customer segmentation
- Top products within each category
- Repeat buyers and subscription behavior
- Revenue contribution by age group

## 3. Power BI Dashboard

An interactive Power BI dashboard was created to visualize customer shopping behavior and support data-driven decision making.

### Dashboard Highlights

- Customer and purchase KPIs
- Product and category analysis
- Customer segmentation
- Subscription analysis
- Discount behavior
- Revenue trends
- Interactive filtering and exploration

![Dashboard](Images/dashboard.png)

## Business Recommendations

Based on the analysis:

- Strengthen subscription benefits to encourage customer retention
- Introduce loyalty initiatives for repeat customers
- Review discount strategies to balance sales growth and profitability
- Promote highly rated and best-selling products
- Focus marketing efforts on high-revenue customer age groups
- Consider targeted strategies for customers using express shipping

## Project Structure

```text
customer-shopping-behavior-analysis/
│
├── README.md
├── Customer_Shopping_Behavior_Report.pdf
│
├── data/
│   └── customer_shopping_behavior.csv
│
├── python/
│   └── customer_shopping_behavior_analysis.py
│
├── sql/
│   └── customer_shopping_behavior_analysis.sql
│
├── powerbi/
│   └── customer_shopping_behavior_dashboard.pbix
│
└── Images/
    └── dashboard.png
