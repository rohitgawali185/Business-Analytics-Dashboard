import pandas as pd
import random
import os
from datetime import datetime, timedelta

# -------------------------------
# Professional Sales Dataset Generator
# -------------------------------

random.seed(42)

# Product configuration
products = {
    "Laptop": {"price": (45000, 70000), "margin": (0.14, 0.18)},
    "Mobile": {"price": (18000, 40000), "margin": (0.12, 0.17)},
    "Tablet": {"price": (15000, 30000), "margin": (0.10, 0.15)}
}

# Region performance multiplier
regions = {
    "Pune": 1.25,
    "Mumbai": 1.15,
    "Nashik": 0.90
}

rows = []

# Generate one year of data
start_date = datetime(2025, 1, 1)

for i in range(365):
    current_date = start_date + timedelta(days=i)

    # Product selection
    product = random.choices(
        ["Laptop", "Mobile", "Tablet"],
        weights=[40, 35, 25]
    )[0]

    # Region selection
    region = random.choices(
        ["Pune", "Mumbai", "Nashik"],
        weights=[40, 35, 25]
    )[0]

    # Base selling price
    base_min, base_max = products[product]["price"]
    sale = random.randint(base_min, base_max)

    # Festival season boost (Oct-Dec)
    if current_date.month in [10, 11, 12]:
        sale *= 1.20

    # Region multiplier
    sale = int(sale * regions[region])

    # Customer count
    customers = random.randint(5, 25)

    # Profit calculation
    margin = random.uniform(*products[product]["margin"])
    profit = int(sale * margin)

    rows.append([
        current_date.strftime("%Y-%m-%d"),
        product,
        region,
        sale,
        profit,
        customers
    ])

# Create DataFrame
df = pd.DataFrame(rows, columns=[
    "Date",
    "Product",
    "Region",
    "Sales",
    "Profit",
    "Customers"
])

# Create data folder automatically
os.makedirs("data", exist_ok=True)

# Save dataset
output_path = os.path.join("data", "sales_data_large.csv")
df.to_csv(output_path, index=False)

# Preview
print("=" * 50)
print("DATASET GENERATED SUCCESSFULLY!")
print("=" * 50)
print(df.head())
print("\nTotal Records:", len(df))
print("Saved at:", output_path)
print("=" * 50)