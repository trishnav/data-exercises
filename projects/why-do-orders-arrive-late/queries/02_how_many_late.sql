-- How many delivered orders came after the promised day?
-- The promised date has the time 00:00:00, so only the day is compared.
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
  COUNT(*) AS delivered,
  SUM(late) AS late,
  ROUND(100.0 * SUM(late) / COUNT(*), 1) AS late_pct
FROM deliveries;
