-- How long does delivery take, how long do we promise, and how late is a late order?
WITH deliveries AS (
  SELECT
    JULIANDAY(DATE(order_purchase_timestamp)) AS bought,
    JULIANDAY(DATE(order_delivered_customer_date)) AS arrived,
    JULIANDAY(DATE(order_estimated_delivery_date)) AS promised
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
)
SELECT
  ROUND(AVG(arrived - bought), 1) AS avg_days_taken,
  ROUND(AVG(promised - bought), 1) AS avg_days_promised,
  ROUND(AVG(CASE WHEN arrived > promised THEN arrived - promised END), 1) AS avg_days_late_when_late
FROM deliveries;
