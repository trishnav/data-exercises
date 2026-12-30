-- Look at README.md for the details of each question.

-- Q1: Cities with more than 100 customers
SELECT city, COUNT(*) AS customers FROM customers GROUP BY city HAVING COUNT(*) > 100;

-- Q2: Customers who applied at least four times
SELECT customer_id, COUNT(*) AS applications FROM applications GROUP BY customer_id HAVING COUNT(*) >= 4;

-- Q3: Branches with a high average personal loan in 2026
SELECT branch_id, ROUND(AVG(principal)) AS avg_principal FROM loans WHERE product = 'personal' AND disbursed_on BETWEEN '2026-01-01' AND '2026-12-31' GROUP BY branch_id HAVING AVG(principal) > 85000;

-- Q4: Approved, rejected and dropped applications for each branch
SELECT branch_id,
  SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) AS approved,
  SUM(CASE WHEN status = 'rejected' THEN 1 ELSE 0 END) AS rejected,
  SUM(CASE WHEN status = 'dropped' THEN 1 ELSE 0 END) AS dropped
FROM applications
GROUP BY branch_id
ORDER BY branch_id;

-- Q5: Approval rate for each channel
SELECT channel,
  COUNT(*) AS applications,
  ROUND(100.0 * SUM(CASE WHEN status = 'approved' THEN 1 ELSE 0 END) / COUNT(*), 1) AS approval_rate
FROM applications
GROUP BY channel
ORDER BY approval_rate DESC;

-- Q6: Loans with three or more unpaid EMIs
SELECT loan_id, COUNT(*) AS unpaid, SUM(amount_due) AS overdue
FROM emis
WHERE paid_on IS NULL
GROUP BY loan_id
HAVING COUNT(*) >= 3
ORDER BY overdue DESC, loan_id;

-- Q7: Branches that reject too many applications
SELECT branch_id,
  COUNT(*) AS decided,
  ROUND(100.0 * SUM(CASE WHEN status = 'rejected' THEN 1 ELSE 0 END) / COUNT(*), 1) AS rejection_rate
FROM applications
WHERE status IN ('approved', 'rejected')
  AND applied_on BETWEEN '2026-01-01' AND '2026-12-31'
GROUP BY branch_id
HAVING COUNT(*) >= 50
  AND 100.0 * SUM(CASE WHEN status = 'rejected' THEN 1 ELSE 0 END) / COUNT(*) > 27
ORDER BY rejection_rate DESC;
