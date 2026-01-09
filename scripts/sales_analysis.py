import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
data = pd.read_csv('../data/sales_data.csv')

# Convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Basic info
print("Data Info:\n", data.info())
print("\nFirst 5 rows:\n", data.head())

# Total sales
total_sales = data['Sales'].sum()
print(f"\nTotal Sales: ${total_sales}")

# Sales by Product
product_sales = data.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\nSales by Product:\n", product_sales)

# Monthly Sales Trend
monthly_sales = data.resample('M', on='Date')['Sales'].sum()
plt.figure(figsize=(10,6))
monthly_sales.plot(marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

# Sales by Region
plt.figure(figsize=(8,5))
sns.barplot(x='Region', y='Sales', data=data, estimator=sum)
plt.title('Sales by Region')
plt.show()

# Top Selling Products
top_products = data.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(5)
plt.figure(figsize=(8,5))
top_products.plot(kind='bar', color='skyblue')
plt.title('Top 5 Products by Quantity Sold')
plt.ylabel('Quantity Sold')
plt.show()
