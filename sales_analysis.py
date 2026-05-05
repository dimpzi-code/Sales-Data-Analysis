print("Program started")
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales_data.csv")

# Display first few rows
print("Dataset:\n", data.head())

# Total Sales
total_sales = data["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Best Selling Product
best_product = data.groupby("Product")["Sales"].sum().idxmax()
print("Best Selling Product:", best_product)

# Sales by Category
category_sales = data.groupby("Category")["Sales"].sum()
print("\nSales by Category:\n", category_sales)

# Plot Sales by Category
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# Plot Total Sales Distribution
data["Sales"].plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution")
plt.ylabel("")
plt.show()
# Monthly Sales (extra feature)
data["Date"] = pd.to_datetime(data["Date"])
monthly_sales = data.groupby(data["Date"].dt.month)["Sales"].sum()

plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()