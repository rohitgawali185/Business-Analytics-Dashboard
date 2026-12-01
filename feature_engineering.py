
import pandas as pd
import os

# -------------------------------
# Feature Engineering
# -------------------------------

# Load dataset
file_path = os.path.join("data", "sales_data_large.csv")
df = pd.read_csv(file_path)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Business Features
df["Month"] = df["Date"].dt.month_name()
df["Month_Number"] = df["Date"].dt.month
df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)
df["Weekday"] = df["Date"].dt.day_name()

# KPIs
df["Average_Order_Value"] = (df["Sales"] / df["Customers"]).round(2)
df["Profit_per_Customer"] = (df["Profit"] / df["Customers"]).round(2)

# Save processed dataset
output_file = os.path.join("data", "sales_data_processed.csv")
df.to_csv(output_file, index=False)

print("="*60)
print("FEATURE ENGINEERING COMPLETED")
print("="*60)
print(df.head())
print("\nNew Columns Added:")
print("- Month")
print("- Month_Number")
print("- Quarter")
print("- Weekday")
print("- Average_Order_Value")
print("- Profit_per_Customer")
print(f"\nSaved File: {output_file}")
print("="*60)