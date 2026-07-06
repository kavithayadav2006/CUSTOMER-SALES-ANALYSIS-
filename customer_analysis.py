import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================
# Create Visualizations Folder
# ==========================

os.makedirs("visualizations", exist_ok=True)

# ==========================
# Load Datasets
# ==========================

sales_data = pd.read_csv("sales_data.csv")
customer_data = pd.read_csv("customer_churn.csv")

# ==========================
# Data Cleaning
# ==========================

sales_data.drop_duplicates(inplace=True)
customer_data.drop_duplicates(inplace=True)

sales_data.fillna(0, inplace=True)
customer_data.fillna(0, inplace=True)

# ==========================
# Convert Date
# ==========================

sales_data["Date"] = pd.to_datetime(sales_data["Date"])

sales_data["Year"] = sales_data["Date"].dt.year
sales_data["Month"] = sales_data["Date"].dt.month_name()
sales_data["Day"] = sales_data["Date"].dt.day

# ==========================
# Display Dataset Information
# ==========================

print("\n========== SALES DATA ==========")
print(sales_data.head())

print("\nShape :", sales_data.shape)

print("\nColumns")
print(sales_data.columns)

print("\nMissing Values")
print(sales_data.isnull().sum())

print("\n========== CUSTOMER DATA ==========")
print(customer_data.head())

print("\nShape :", customer_data.shape)

print("\nColumns")
print(customer_data.columns)

print("\nMissing Values")
print(customer_data.isnull().sum())

# ==========================
# SALES ANALYSIS
# ==========================

total_revenue = sales_data["Total_Sales"].sum()

average_revenue = sales_data["Total_Sales"].mean()

highest_sale = sales_data["Total_Sales"].max()

lowest_sale = sales_data["Total_Sales"].min()

best_product = sales_data.groupby("Product")["Quantity"].sum().idxmax()

monthly_sales = sales_data.groupby("Month")["Total_Sales"].sum()

region_sales = sales_data.groupby("Region")["Total_Sales"].sum()

product_sales = sales_data.groupby("Product")["Total_Sales"].sum()

# ==========================
# CUSTOMER ANALYSIS
# ==========================

total_customers = len(customer_data)

average_monthly_charge = customer_data["MonthlyCharges"].mean()

average_total_charge = customer_data["TotalCharges"].mean()

contract_summary = customer_data.groupby("Contract").size()

payment_summary = customer_data.groupby("PaymentMethod").size()

churn_summary = customer_data.groupby("Churn").size()

# ==========================
# Pivot Table
# ==========================

pivot_table = pd.pivot_table(
    sales_data,
    values="Total_Sales",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)

print("\n========== PIVOT TABLE ==========")
print(pivot_table)

# ==========================
# FILTERING
# ==========================

high_sales = sales_data[
    (sales_data["Total_Sales"] > 100000) &
    (sales_data["Region"] == "East")
]

print("\nHigh Sales in East Region")
print(high_sales.head())

# ==========================
# BAR CHART
# ==========================

plt.figure(figsize=(8,5))

product_sales.plot(kind="bar")

plt.title("Revenue by Product")

plt.xlabel("Product")

plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("visualizations/product_sales.png")

plt.close()

# ==========================
# LINE CHART
# ==========================

daily_sales = sales_data.groupby("Date")["Total_Sales"].sum()

plt.figure(figsize=(10,5))

daily_sales.plot()

plt.title("Sales Trend")

plt.xlabel("Date")

plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("visualizations/sales_trend.png")

plt.close()

# ==========================
# PIE CHART
# ==========================

plt.figure(figsize=(7,7))

region_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title("Revenue by Region")

plt.tight_layout()

plt.savefig("visualizations/region_sales.png")

plt.close()

# ==========================
# CUSTOMER CONTRACT CHART
# ==========================

plt.figure(figsize=(8,5))

contract_summary.plot(kind="bar")

plt.title("Customers by Contract Type")

plt.xlabel("Contract")

plt.ylabel("Customers")

plt.tight_layout()

plt.savefig("visualizations/customer_contract.png")

plt.close()

# ==========================
# FINAL REPORT
# ==========================

print("\n=========== CUSTOMER SALES REPORT ===========")

print(f"Total Revenue          : ₹{total_revenue:,.2f}")

print(f"Average Revenue        : ₹{average_revenue:,.2f}")

print(f"Highest Sale           : ₹{highest_sale:,.2f}")

print(f"Lowest Sale            : ₹{lowest_sale:,.2f}")

print(f"Best Selling Product   : {best_product}")

print(f"Total Customers        : {total_customers}")

print(f"Average Monthly Charge : ₹{average_monthly_charge:.2f}")

print(f"Average Total Charge   : ₹{average_total_charge:.2f}")

print("\nContract Summary")
print(contract_summary)

print("\nPayment Method Summary")
print(payment_summary)

print("\nChurn Summary")
print(churn_summary)

print("\nCharts created successfully!")

print("Check the 'visualizations' folder.")