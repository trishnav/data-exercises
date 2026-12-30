-- Look at README.md for the details of each question.

-- Q1: Every application, with its loan_id if it has one
SELECT a.app_id, a.status, l.loan_id
FROM applications AS a
LEFT JOIN loans AS l ON l.app_id = a.app_id;

-- Q2: Approved applications that never became a loan
SELECT a.app_id, a.customer_id, a.applied_on
FROM applications AS a
LEFT JOIN loans AS l ON l.app_id = a.app_id
WHERE a.status = 'approved'
  AND l.loan_id IS NULL;

-- Q3: Loans that have no EMI in the books yet
SELECT l.loan_id, l.disbursed_on
FROM loans AS l
LEFT JOIN emis AS e ON e.loan_id = l.loan_id
WHERE e.emi_id IS NULL;

-- Q4: Loans per branch in October 2026, zeros included
SELECT b.branch_name, COUNT(l.loan_id) AS loans
FROM branches AS b
LEFT JOIN loans AS l
  ON l.branch_id = b.branch_id
 AND l.disbursed_on >= '2026-10-01'
 AND l.disbursed_on < '2026-11-01'
GROUP BY b.branch_id, b.branch_name
ORDER BY loans DESC, b.branch_name;

-- Q5: Customers who applied but never got a loan
SELECT c.customer_id, c.full_name, COUNT(*) AS applications
FROM customers AS c
JOIN applications AS a ON a.customer_id = c.customer_id
LEFT JOIN loans AS l ON l.customer_id = c.customer_id
WHERE l.loan_id IS NULL
GROUP BY c.customer_id, c.full_name
ORDER BY applications DESC, c.customer_id;

-- Q6: Branches below target in October 2026
SELECT b.branch_name,
       b.monthly_target_lakh AS target_lakh,
       ROUND(COALESCE(SUM(l.principal), 0) / 100000.0, 2) AS lent_lakh
FROM branches AS b
LEFT JOIN loans AS l
  ON l.branch_id = b.branch_id
 AND l.disbursed_on >= '2026-10-01'
 AND l.disbursed_on < '2026-11-01'
GROUP BY b.branch_id, b.branch_name, b.monthly_target_lakh
HAVING COALESCE(SUM(l.principal), 0) / 100000.0 < b.monthly_target_lakh;
