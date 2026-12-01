import pandas as pd
import matplotlib.pyplot as plt
import os

# --------------------------------
# Load Processed Dataset
# --------------------------------

file_path = os.path.join("data", "sales_data_processed.csv")
df = pd.read_csv(file_path)

# Create charts folder
os.makedirs("charts", exist_ok=True)


# --------------------------------
# 1. Monthly Sales Trend
# --------------------------------

monthly_sales = (
    df.groupby(["Month_Number", "Month"])["Sales"]
    .sum()
    .reset_index()
    .sort_values("Month_Number")
)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("charts/monthly_sales_trend.png", dpi=300)
plt.close()


# --------------------------------
# 2. Monthly Profit Trend
# --------------------------------

monthly_profit = (
    df.groupby(["Month_Number", "Month"])["Profit"]
    .sum()
    .reset_index()
    .sort_values("Month_Number")
)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_profit["Month"],
    monthly_profit["Profit"],
    marker="o"
)

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit (₹)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("charts/monthly_profit_trend.png", dpi=300)
plt.close()


# --------------------------------
# 3. Product-wise Sales
# --------------------------------

product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

plt.bar(
    product_sales.index,
    product_sales.values
)

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales (₹)")
plt.tight_layout()

plt.savefig("charts/product_sales.png", dpi=300)
plt.close()


# --------------------------------
# 4. Product-wise Profit
# --------------------------------

product_profit = (
    df.groupby("Product")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

plt.bar(
    product_profit.index,
    product_profit.values
)

plt.title("Profit by Product")
plt.xlabel("Product")
plt.ylabel("Profit (₹)")
plt.tight_layout()

plt.savefig("charts/product_profit.png", dpi=300)
plt.close()


# --------------------------------
# 5. Region-wise Sales
# --------------------------------

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

plt.bar(
    region_sales.index,
    region_sales.values
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales (₹)")
plt.tight_layout()

plt.savefig("charts/region_sales.png", dpi=300)
plt.close()


# --------------------------------
# 6. Region-wise Sales vs Profit
# --------------------------------

region_analysis = (
    df.groupby("Region")[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

plt.figure(figsize=(9, 5))

x = range(len(region_analysis))

plt.bar(
    [i - 0.2 for i in x],
    region_analysis["Sales"],
    width=0.4,
    label="Sales"
)

plt.bar(
    [i + 0.2 for i in x],
    region_analysis["Profit"],
    width=0.4,
    label="Profit"
)

plt.xticks(
    x,
    region_analysis.index
)

plt.title("Regional Sales vs Profit")
plt.xlabel("Region")
plt.ylabel("Amount (₹)")
plt.legend()

plt.tight_layout()

plt.savefig("charts/region_sales_vs_profit.png", dpi=300)
plt.close()


# --------------------------------
# Completion Message
# --------------------------------

print("=" * 60)
print("ALL 6 CHARTS GENERATED SUCCESSFULLY!")
print("=" * 60)

print("\nCharts folder contains:")

print("1. monthly_sales_trend.png")
print("2. monthly_profit_trend.png")
print("3. product_sales.png")
print("4. product_profit.png")
print("5. region_sales.png")
print("6. region_sales_vs_profit.png")

print("\nEDA Charts Completed Successfully!")