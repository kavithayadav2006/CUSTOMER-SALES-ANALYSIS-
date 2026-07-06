# Customer Sales Analysis Report

## Project Information

**Project Name:** Customer Sales Analysis

**Week:** 5 – Advanced Data Manipulation with Pandas

**Tools Used:**
- Python 3.11.9
- Pandas
- Matplotlib
- Visual Studio Code
- GitHub

---

# Project Overview

The purpose of this project is to analyze customer and sales data using Python. The project demonstrates advanced Pandas operations such as data cleaning, grouping, aggregation, filtering, pivot tables, datetime processing, and data visualization.

---

# Objectives

- Load multiple datasets.
- Clean missing and duplicate data.
- Perform customer and sales analysis.
- Create pivot tables.
- Generate professional visualizations.
- Identify business insights.

---

# Dataset Information

## sales_data.csv

Contains sales transaction details.

Columns:
- Date
- Product
- Quantity
- Price
- Customer_ID
- Region
- Total_Sales

Rows:
- 100

---

## customer_churn.csv

Contains customer information.

Columns:
- CustomerID
- Tenure
- MonthlyCharges
- TotalCharges
- Contract
- PaymentMethod
- PaperlessBilling
- SeniorCitizen
- Churn

Rows:
- 500

---

# Data Cleaning

The following data cleaning operations were performed:

- Removed duplicate records.
- Filled missing values.
- Converted Date column into datetime format.
- Extracted Year, Month, and Day.

---

# Data Analysis

The project calculated:

- Total Revenue
- Average Revenue
- Highest Sale
- Lowest Sale
- Best Selling Product
- Total Customers
- Average Monthly Charges
- Average Total Charges

The project also analyzed:

- Customer Contracts
- Payment Methods
- Customer Churn

---

# Grouping and Aggregation

The following aggregation techniques were used:

- Group by Product
- Group by Region
- Group by Month

These operations helped summarize business performance.

---

# Pivot Table

A Pivot Table was created using:

- Region
- Product
- Total Sales

This provides an easy summary of sales across different regions.

---

# Filtering

Multiple conditions were applied to identify:

- High-value sales
- East region sales above ₹100000

---

# Data Visualization

The project generated the following charts:

1. Product Sales (Bar Chart)

2. Sales Trend (Line Chart)

3. Region Sales Distribution (Pie Chart)

4. Customer Contract Distribution (Bar Chart)

All charts are saved inside the **visualizations** folder.

---

# Results

Total Revenue

₹12,365,048.00

Average Revenue

₹123,650.48

Highest Sale

₹373,932.00

Lowest Sale

₹6,540.00

Best Selling Product

Laptop

Total Customers

500

Average Monthly Charges

₹113.64

Average Total Charges

₹4237.88

---

# Business Insights

- Laptop is the best-selling product.
- East region generated several high-value sales.
- Most customers use Credit Card or Bank Transfer payment methods.
- Month-to-Month contracts are common among customers.
- Customer churn is relatively low compared to active customers.

---

# Challenges Faced

- Understanding advanced Pandas functions.
- Working with multiple datasets.
- Creating pivot tables.
- Designing professional charts.

---

# Conclusion

This project successfully demonstrates advanced data manipulation using Pandas and data visualization using Matplotlib. The analysis provides meaningful insights into sales performance and customer behavior, making it useful for business decision-making.

---

# Future Improvements

- Merge datasets using matching customer IDs.
- Create an interactive dashboard.
- Add more business KPIs.
- Export reports to PDF automatically.