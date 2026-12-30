-- Look at README.md for the details of each question.

-- Q1: Every loan with the name of its branch
SELECT l.loan_id, l.principal, b.branch_name
FROM loans AS l
JOIN branches AS b ON b.branch_id = l.branch_id;

-- Q2: Who took a loan of 145,000 or more
SELECT c.full_name, c.city, l.principal
FROM loans AS l
JOIN customers AS c ON c.customer_id = l.customer_id
WHERE l.principal >= 145000
ORDER BY l.principal DESC, l.loan_id;

-- Q3: Loans and money lent per branch
SELECT b.branch_name, COUNT(*) AS loans, SUM(l.principal) AS total_lent
FROM loans AS l
JOIN branches AS b ON b.branch_id = l.branch_id
GROUP BY b.branch_id, b.branch_name
ORDER BY total_lent DESC;

-- Q4: Loans and average loan per occupation
SELECT c.occupation, COUNT(*) AS loans, ROUND(AVG(l.principal), 0) AS avg_loan
FROM loans AS l
JOIN customers AS c ON c.customer_id = l.customer_id
GROUP BY c.occupation;

-- Q5: Loans to farmers in November 2026, with customer and branch names
SELECT c.full_name, b.branch_name, l.product, l.principal
FROM loans AS l
JOIN customers AS c ON c.customer_id = l.customer_id
JOIN branches AS b ON b.branch_id = l.branch_id
WHERE c.occupation = 'farmer'
  AND l.disbursed_on >= '2026-11-01'
  AND l.disbursed_on < '2026-12-01';

-- Q6: Average days from application to money, per channel
SELECT a.channel,
       COUNT(*) AS loans,
       ROUND(AVG(julianday(l.disbursed_on) - julianday(a.applied_on)), 1) AS avg_days
FROM applications AS a
JOIN loans AS l ON l.app_id = a.app_id
GROUP BY a.channel
ORDER BY avg_days DESC;
