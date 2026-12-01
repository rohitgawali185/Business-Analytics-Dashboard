import pandas as pd
import os

# --------------------------------
# Load Processed Dataset
# --------------------------------

file_path = os.path.join("data", "sales_data_processed.csv")

df = pd.read_csv(file_path)

print("=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)


# --------------------------------
# 1. Dataset Overview
# --------------------------------

print("\n1. DATASET OVERVIEW")
print("-" * 40)

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumns:")
print(df.columns.tolist())


# --------------------------------
# 2. Overall KPIs
# --------------------------------

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_customers = df["Customers"].sum()

profit_margin = (total_profit / total_sales) * 100

average_order_value = df["Average_Order_Value"].mean()

print("\n2. OVERALL BUSINESS KPIs")
print("-" * 40)

print(f"Total Sales       : ₹{total_sales:,.2f}")
print(f"Total Profit      : ₹{total_profit:,.2f}")
print(f"Total Customers   : {total_customers:,}")
print(f"Profit Margin     : {profit_margin:.2f}%")
print(f"Average Order Value: ₹{average_order_value:,.2f}")


# --------------------------------
# 3. Product Analysis
# --------------------------------

product_analysis = df.groupby("Product").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Customers": "sum"
}).sort_values("Sales", ascending=False)

product_analysis["Profit_Margin"] = (
    product_analysis["Profit"] /
    product_analysis["Sales"] * 100
).round(2)

print("\n3. PRODUCT PERFORMANCE")
print("-" * 40)

print(product_analysis)


# --------------------------------
# 4. Region Analysis
# --------------------------------

region_analysis = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Customers": "sum"
}).sort_values("Sales", ascending=False)

region_analysis["Profit_Margin"] = (
    region_analysis["Profit"] /
    region_analysis["Sales"] * 100
).round(2)

print("\n4. REGION PERFORMANCE")
print("-" * 40)

print(region_analysis)


# --------------------------------
# 5. Monthly Analysis
# --------------------------------

monthly_analysis = df.groupby(
    ["Month_Number", "Month"]
).agg({
    "Sales": "sum",
    "Profit": "sum",
    "Customers": "sum"
}).sort_index()

monthly_analysis["Profit_Margin"] = (
    monthly_analysis["Profit"] /
    monthly_analysis["Sales"] * 100
).round(2)

print("\n5. MONTHLY PERFORMANCE")
print("-" * 40)

print(monthly_analysis)


# --------------------------------
# 6. Best Product
# --------------------------------

best_product = product_analysis["Sales"].idxmax()

print("\n6. BEST PERFORMING PRODUCT")
print("-" * 40)
print("Best Product:", best_product)


# --------------------------------
# 7. Best Region
# --------------------------------

best_region = region_analysis["Sales"].idxmax()

print("\n7. BEST PERFORMING REGION")
print("-" * 40)
print("Best Region:", best_region)


# --------------------------------
# 8. Highest Profit Product
# --------------------------------

highest_profit_product = product_analysis["Profit"].idxmax()

print("\n8. HIGHEST PROFIT PRODUCT")
print("-" * 40)
print("Product:", highest_profit_product)


# --------------------------------
# 9. Highest Profit Month
# --------------------------------

highest_profit_month = monthly_analysis["Profit"].idxmax()

print("\n9. HIGHEST PROFIT MONTH")
print("-" * 40)
print("Month:", highest_profit_month)


print("\n" + "=" * 60)
print("EDA ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)