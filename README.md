 # CODING SAMURAI INTERNSHIP TASK

## 📊 Sales Data Analysis Using Python

### 📌 Project Description
This project performs a beginner-level Data Science analysis on retail sales data. 
The goal is to clean the data, perform basic statistical analysis, and visualize insights 
using Python libraries.

---

## 🛠 Tools & Technologies
- Python
- Pandas
- Matplotlib

---

## 📁 Dataset
The dataset (`sales_data.csv`) contains the following columns:
- Date
- Product
- Category
- Quantity
- Price

A new feature **Total_Sales** is created by multiplying Quantity and Price.

---

## 🔍 Steps Performed
1. Data Loading
2. Data Understanding
3. Data Cleaning
4. Feature Engineering
5. Descriptive Statistics
6. Product-wise Sales Analysis
7. Data Visualization

---

## 📊 Visualizations
- Product-wise Sales Bar Chart
- Category-wise Sales Pie Chart

---

## 📈 Key Insights
- Laptops and Mobiles generate the highest revenue.
- High-priced products contribute more to total sales.
- Fashion products have lower revenue compared to Electronics.

---

## ▶️ How to Run the Project
```bash
pip install pandas matplotlib
python sales_analysis.py


---



```python
product_sales.plot(kind='bar')
plt.title("Product Wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.savefig("output_images/product_wise_sales.png")
plt.show()



---

## 🧑‍💻 Author
**Vinayak Sonavale**  
MCA Student  
