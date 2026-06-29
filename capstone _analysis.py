import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sales_data.csv")

df['Date'] = pd.to_datetime(df['Date'])

print("===== BUSINESS ANALYSIS REPORT =====")

total_revenue = df['Total_Sales'].sum()
print("Total Revenue:", total_revenue)

avg_sales = df['Total_Sales'].mean()
print("Average Sales:", round(avg_sales, 2))

top_product = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
print("\nTop Products:")
print(top_product)

region_sales = df.groupby('Region')['Total_Sales'].sum()
print("\nSales By Region:")
print(region_sales)

monthly_sales = df.groupby(df['Date'].dt.month)['Total_Sales'].sum()
print("\nMonthly Sales:")
print(monthly_sales)

correlation = df[['Quantity', 'Price', 'Total_Sales']].corr()
print("\nCorrelation Matrix:")
print(correlation)

plt.figure(figsize=(6,4))
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("region_sales.png")

plt.figure(figsize=(6,4))
top_product.plot(kind='bar')
plt.title("Product Performance")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("product_sales.png")

plt.figure(figsize=(6,4))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_sales.png")

plt.figure(figsize=(6,4))
df['Quantity'].hist()
plt.title("Quantity Distribution")
plt.tight_layout()
plt.savefig("quantity_distribution.png")

plt.figure(figsize=(6,4))
plt.scatter(df['Price'], df['Total_Sales'])
plt.title("Price vs Total Sales")
plt.xlabel("Price")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("price_vs_sales.png")

print("\n5 Charts Created Successfully!")