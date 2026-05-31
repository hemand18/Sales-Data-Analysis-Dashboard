USE sales_analysis;

-- 1. Total Revenue
SELECT ROUND(SUM(sales), 2) AS total_revenue
FROM sales_data;

-- 2. Monthly Revenue Trend
SELECT
    YEAR(order_date) AS year,
    MONTH(order_date) AS month,
    ROUND(SUM(sales), 2) AS revenue
FROM sales_data
GROUP BY year, month
ORDER BY year, month;

-- 3. Top 10 Products by Sales
SELECT
    product_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales_data
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Region-wise Sales
SELECT
    region,
    ROUND(SUM(sales), 2) AS regional_sales
FROM sales_data
GROUP BY region
ORDER BY regional_sales DESC;

-- 5. Category-wise Sales
SELECT
    category,
    ROUND(SUM(sales), 2) AS category_sales
FROM sales_data
GROUP BY category
ORDER BY category_sales DESC;

-- 6. Top 10 Profitable Products
SELECT
    product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 10;