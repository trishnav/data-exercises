-- Which routes, from seller state to customer state, have the most late orders?
WITH deliveries AS (
  SELECT
    order_id,
    customer_id,
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
),
order_seller_states AS (
  SELECT DISTINCT i.order_id, s.seller_state
  FROM order_items AS i
  JOIN sellers AS s ON s.seller_id = i.seller_id
)
SELECT
  o.seller_state,
  c.customer_state,
  COUNT(*) AS delivered,
  SUM(d.late) AS late,
  ROUND(100.0 * SUM(d.late) / COUNT(*), 1) AS late_pct
FROM deliveries AS d
JOIN order_seller_states AS o ON o.order_id = d.order_id
JOIN customers AS c ON c.customer_id = d.customer_id
GROUP BY o.seller_state, c.customer_state
ORDER BY late DESC
LIMIT 10;
