-- Look at README.md for the details of each question.

-- Q1: The approval rate of the whole lender
SELECT ROUND(100.0 * SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) / COUNT(*), 1) AS approval_rate
FROM applications
WHERE status IN ('approved', 'rejected');

-- Q2: The approval rate of each product
SELECT product,
       ROUND(100.0 * SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) / COUNT(*), 1) AS approval_rate
FROM applications
WHERE status IN ('approved', 'rejected')
GROUP BY product;

-- Q3: The on-time rate of each month from June 2026
SELECT strftime('%Y-%m', due_date) AS month,
       ROUND(100.0 * SUM(CASE WHEN paid_on <= due_date THEN 1 ELSE 0 END) / COUNT(*), 1) AS on_time_rate
FROM emis
WHERE due_date >= '2026-06-01'
GROUP BY month
ORDER BY month;

-- Q4: The overdue amount and the number of overdue loans
SELECT SUM(amount_due - amount_paid) AS overdue_amount,
       COUNT(DISTINCT loan_id) AS overdue_loans
FROM emis
WHERE paid_on IS NULL AND due_date < '2026-11-30';

-- Q5: Overdue loans by days past due
WITH oldest AS (
    SELECT loan_id, julianday('2026-11-30') - julianday(MIN(due_date)) AS days_past_due
    FROM emis
    WHERE paid_on IS NULL AND due_date < '2026-11-30'
    GROUP BY loan_id
)
SELECT CASE WHEN days_past_due <= 30 THEN '1-30'
            WHEN days_past_due <= 90 THEN '31-90'
            ELSE 'over 90' END AS bucket,
       COUNT(*) AS loans
FROM oldest
GROUP BY bucket
ORDER BY bucket;

-- Q6: Every branch against its target in October 2026
SELECT b.branch_name,
       COALESCE(SUM(l.principal), 0) / 100000.0 AS disbursed_lakh,
       b.monthly_target_lakh AS target_lakh,
       ROUND(COALESCE(SUM(l.principal), 0) / 1000.0 / b.monthly_target_lakh, 1) AS percent_of_target
FROM branches AS b
LEFT JOIN loans AS l
       ON l.branch_id = b.branch_id
      AND l.disbursed_on BETWEEN '2026-10-01' AND '2026-10-31'
GROUP BY b.branch_id, b.branch_name, b.monthly_target_lakh
ORDER BY percent_of_target DESC;
