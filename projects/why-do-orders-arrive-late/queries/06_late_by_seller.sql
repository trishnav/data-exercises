-- Which five sellers with at least 100 delivered orders are late most often?
-- An order can hold many items of one seller, so we first keep each order and seller pair once.
WITH deliveries AS (
  SELECT
    order_id,
    customer_id,
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
),
order_sellers AS (
  SELECT DISTINCT order_id, seller_id
  FROM order_items
)
SELECT
  s.seller_id,
  s.seller_city,
  s.seller_state,
  COUNT(*) AS delivered,
  SUM(d.late) AS late,
  ROUND(100.0 * SUM(d.late) / COUNT(*), 1) AS late_pct
FROM deliveries AS d
JOIN order_sellers AS os ON os.order_id = d.order_id
JOIN sellers AS s ON s.seller_id = os.seller_id
GROUP BY s.seller_id, s.seller_city, s.seller_state
HAVING COUNT(*) >= 100
ORDER BY late_pct DESC
LIMIT 5;
