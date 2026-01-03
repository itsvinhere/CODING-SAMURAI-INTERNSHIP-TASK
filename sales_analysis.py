import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sales_data.csv")
print(data)

print(data.info())
print(data.describe())

data.dropna(inplace=True)
data['Date'] = pd.to_datetime(data['Date'])

data['Total_Sales'] = data['Quantity'] * data['Price']
print(data)

print("Total Revenue:", data['Total_Sales'].sum())
print("Average Sale:", data['Total_Sales'].mean())
print("Maximum Sale:", data['Total_Sales'].max())
print("Minimum Sale:", data['Total_Sales'].min())


product_sales = data.groupby('Product')['Total_Sales'].sum()
print(product_sales)


category_sales = data.groupby('Category')['Total_Sales'].sum()
print(category_sales)

product_sales.plot(kind='bar')
plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()


category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Category Wise Sales")
plt.ylabel("")
plt.show()


data['Month'] = data['Date'].dt.month
monthly_sales = data.groupby('Month')['Total_Sales'].sum()

monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()

