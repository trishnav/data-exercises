-- Where is the time lost: before the seller hands over the parcel, or on the road?
-- Here we keep the time of day, because these are durations and not a promise about a day.
WITH deliveries AS (
  SELECT
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late,
    JULIANDAY(order_delivered_carrier_date) - JULIANDAY(order_approved_at) AS seller_days,
    JULIANDAY(order_delivered_customer_date) - JULIANDAY(order_delivered_carrier_date) AS carrier_days
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
)
SELECT
  CASE WHEN late THEN 'late' ELSE 'on time' END AS delivery,
  COUNT(*) AS orders,
  ROUND(AVG(seller_days), 1) AS avg_seller_days,
  ROUND(AVG(carrier_days), 1) AS avg_carrier_days
FROM deliveries
GROUP BY late;
