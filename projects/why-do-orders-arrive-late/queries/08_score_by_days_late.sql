-- Does the score keep falling as the delay grows?
WITH deliveries AS (
  SELECT
    order_id,
    JULIANDAY(DATE(order_delivered_customer_date)) - JULIANDAY(DATE(order_estimated_delivery_date)) AS days_late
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
  CASE
    WHEN days_late <= 0 THEN '1. on time'
    WHEN days_late <= 3 THEN '2. 1 to 3 days late'
    WHEN days_late <= 7 THEN '3. 4 to 7 days late'
    ELSE '4. 8 or more days late'
  END AS delay,
  COUNT(*) AS orders,
  ROUND(AVG(score), 2) AS avg_score
FROM deliveries AS d
JOIN order_scores AS s ON s.order_id = d.order_id
GROUP BY delay
ORDER BY delay;
