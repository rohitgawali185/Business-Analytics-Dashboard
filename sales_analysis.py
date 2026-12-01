import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Business_Analytics_Project/sales_data.csv")

print("===== BUSINESS ANALYTICS REPORT =====")

total_sales = data["Sales"].sum()
total_profit = data["Profit"].sum()
total_customers = data["Customers"].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)
print("Total Customers:", total_customers)


print("\n===== PRODUCT ANALYSIS =====")

product_analysis = data.groupby("Product").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Customers": "sum"
})

print(product_analysis)


print("\n===== REGION-WISE SALES =====")

region_sales = data.groupby("Region")["Sales"].sum()

print(region_sales)


print("\n===== AVERAGE SALES PER CUSTOMER =====")

sales = data.groupby("Product")["Sales"].sum()
customers = data.groupby("Product")["Customers"].sum()

average_sales = sales / customers

print(average_sales)


print("\nShowing Product Sales and Profit Chart...")

product_data = data.groupby("Product")[["Sales", "Profit"]].sum()

product_data.plot(kind="bar")

plt.title("Product-wise Sales and Profit")
plt.xlabel("Product")
plt.ylabel("Amount")

plt.tight_layout()
plt.show()


print("\nShowing Region Sales Chart...")

region_sales.plot(kind="bar")

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()