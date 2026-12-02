-- Monthly revenue and units sold
SELECT
    strftime('%Y-%m', order_date) AS month,
    ROUND(SUM(revenue), 2) AS revenue,
    SUM(quantity) AS units_sold
FROM sales
GROUP BY month
ORDER BY month;

-- Revenue by product category
SELECT
    category,
    ROUND(SUM(revenue), 2) AS revenue,
    SUM(quantity) AS units_sold
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- Revenue by region
SELECT
    region,
    ROUND(SUM(revenue), 2) AS revenue,
    COUNT(DISTINCT transaction_id) AS transactions
FROM sales
GROUP BY region
ORDER BY revenue DESC;

-- Top five products by revenue
SELECT
    product,
    ROUND(SUM(revenue), 2) AS revenue,
    SUM(quantity) AS units_sold
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 5;
