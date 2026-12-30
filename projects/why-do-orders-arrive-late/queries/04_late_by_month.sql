-- Which months of purchase had the most late orders? Months with under 100 orders are left out.
WITH deliveries AS (
  SELECT
    STRFTIME('%Y-%m', order_purchase_timestamp) AS month,
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
)
SELECT
  month,
  COUNT(*) AS delivered,
  SUM(late) AS late,
  ROUND(100.0 * SUM(late) / COUNT(*), 1) AS late_pct
FROM deliveries
GROUP BY month
HAVING COUNT(*) >= 100
ORDER BY month;
