import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv(
    "data/cleaned_sales_data.csv",
    encoding="latin1"
)

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# Convert date column
df['order_date'] = pd.to_datetime(df['order_date'])

# -------------------------
# 1. Monthly Revenue Trend
# -------------------------

df['month_year'] = df['order_date'].dt.to_period('M')

monthly_sales = (
    df.groupby('month_year')['sales']
    .sum()
)

plt.figure(figsize=(10, 5))
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/monthly_revenue.png"
)

plt.show()

# -------------------------
# 2. Region-wise Sales
# -------------------------

region_sales = (
    df.groupby('region')['sales']
    .sum()
)

plt.figure(figsize=(8, 5))
region_sales.plot(kind='bar')

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/regional_sales.png"
)

plt.show()

# -------------------------
# 3. Category-wise Sales
# -------------------------

category_sales = (
    df.groupby('category')['sales']
    .sum()
)

plt.figure(figsize=(8, 5))
category_sales.plot(kind='bar')

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/category_sales.png"
)

plt.show()

# -------------------------
# 4. Top 10 Products
# -------------------------

top_products = (
    df.groupby('product_name')['sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
top_products.plot(kind='bar')

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig(
    "visualizations/top_products.png"
)

plt.show()

print("Charts generated successfully!")