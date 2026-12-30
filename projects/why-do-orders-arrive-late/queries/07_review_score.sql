-- What review score do late and on-time orders get?
-- Some orders have two or three reviews, so we first take one average score per order.
WITH deliveries AS (
  SELECT
    order_id,
    customer_id,
    DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) AS late
  FROM orders
  WHERE order_status = 'delivered'
    AND order_delivered_customer_date IS NOT NULL
),
order_scores AS (
  SELECT order_id, AVG(review_score) AS score
  FROM reviews
  GROUP BY order_id
)
SELECT
  CASE WHEN d.late THEN 'late' ELSE 'on time' END AS delivery,
  COUNT(*) AS orders,
  ROUND(AVG(s.score), 2) AS avg_score
FROM deliveries AS d
JOIN order_scores AS s ON s.order_id = d.order_id
GROUP BY d.late;
