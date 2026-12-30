-- Which customer states wait past the promised day most often? States with under 100 orders are left out.
WITH deliveries AS (
  SELECT
    order_id,
    customer_id,
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
)
SELECT
  c.customer_state,
  COUNT(*) AS delivered,
  SUM(d.late) AS late,
  ROUND(100.0 * SUM(d.late) / COUNT(*), 1) AS late_pct
FROM deliveries AS d
JOIN customers AS c ON c.customer_id = d.customer_id
GROUP BY c.customer_state
HAVING COUNT(*) >= 100
ORDER BY late_pct DESC;
