# Customer Sales Analysis

## Project Overview

This project analyzes customer and sales datasets using Python, Pandas, and Matplotlib. It demonstrates advanced data manipulation techniques such as data cleaning, grouping, filtering, pivot tables, and data visualization. The project generates business insights from sales and customer information.

---

## Objectives

- Load customer and sales datasets.
- Clean and prepare the data.
- Perform advanced data analysis using Pandas.
- Create pivot tables for data summarization.
- Generate professional charts using Matplotlib.
- Identify important business insights.

---

## Features

- Load CSV datasets
- Handle missing values
- Remove duplicate records
- Convert date columns into datetime format
- Extract Year, Month, and Day
- Group and aggregate data
- Filter data using multiple conditions
- Create Pivot Tables
- Generate multiple visualizations
- Produce a customer sales report

---

## Technologies Used

- Python 3.11.9
- Pandas
- Matplotlib
- Visual Studio Code
- GitHub

---

## Project Structure

```
Customer_Sales_Analysis
│
├── customer_analysis.py
├── sales_data.csv
├── customer_churn.csv
├── README.md
├── requirements.txt
├── analysis_report.md
│
└── visualizations
      ├── product_sales.png
      ├── sales_trend.png
      ├── region_sales.png
      └── customer_contract.png
```

---

## Dataset Information

### sales_data.csv

Contains sales information including:

- Date
- Product
- Quantity
- Price
- Customer ID
- Region
- Total Sales

### customer_churn.csv

Contains customer information including:

- Customer ID
- Tenure
- Monthly Charges
- Total Charges
- Contract
- Payment Method
- Paperless Billing
- Senior Citizen
- Churn Status

---

## Analysis Performed

The project performs the following operations:

- Data Loading
- Data Cleaning
- Missing Value Handling
- Duplicate Removal
- Date Conversion
- Data Filtering
- Group By Operations
- Aggregation
- Pivot Table Creation
- Sales Analysis
- Customer Analysis
- Data Visualization

---

## Charts Generated

The program automatically creates the following charts:

- Product Sales (Bar Chart)
- Sales Trend (Line Chart)
- Region Sales (Pie Chart)
- Customer Contract Distribution (Bar Chart)

All charts are saved inside the **visualizations** folder.

---

## Key Results

- Total Revenue
- Average Revenue
- Highest Sale
- Lowest Sale
- Best Selling Product
- Total Customers
- Average Monthly Charges
- Average Total Charges
- Contract Summary
- Payment Method Summary
- Customer Churn Summary

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python customer_analysis.py
```

---

## Output

The program displays:

- Dataset Information
- Missing Values
- Pivot Table
- Sales Report
- Customer Report
- Business Insights

It also saves all generated charts inside the **visualizations** folder.

---

## Conclusion

This project demonstrates advanced data manipulation and visualization using Python. It helps understand customer behavior, sales performance, and business trends through data analysis and graphical representations.