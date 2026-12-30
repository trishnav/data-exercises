-- Look at README.md for the details of each question.

-- Q1: The second highest income in each occupation
WITH ranked AS (
    SELECT occupation, monthly_income,
           DENSE_RANK() OVER (PARTITION BY occupation ORDER BY monthly_income DESC) AS place
    FROM customers
)
SELECT DISTINCT occupation, monthly_income AS second_highest
FROM ranked
WHERE place = 2;

-- Q2: The top two cities in each state
WITH cities AS (
    SELECT state, city, COUNT(*) AS customers
    FROM customers
    GROUP BY state, city
), ranked AS (
    SELECT state, city, customers,
           RANK() OVER (PARTITION BY state ORDER BY customers DESC) AS place
    FROM cities
)
SELECT state, city, customers
FROM ranked
WHERE place <= 2
ORDER BY state, customers DESC;

-- Q3: Where each customer stands today
WITH numbered AS (
    SELECT status,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY applied_on DESC, app_id DESC) AS newest
    FROM applications
)
SELECT status, COUNT(*) AS customers
FROM numbered
WHERE newest = 1
GROUP BY status;

-- Q4: Month over month in 2026
WITH monthly AS (
    SELECT strftime('%Y-%m', applied_on) AS month, COUNT(*) AS applications
    FROM applications
    GROUP BY month
), compared AS (
    SELECT month, applications,
           LAG(applications) OVER (ORDER BY month) AS previous
    FROM monthly
)
SELECT month, applications,
       ROUND(100.0 * (applications - previous) / previous, 1) AS change_pct
FROM compared
WHERE month >= '2026-01'
ORDER BY month;

-- Q5: Old borrowers who went quiet
SELECT state, COUNT(*) AS customers
FROM customers
WHERE customer_id IN (SELECT customer_id FROM loans WHERE disbursed_on < '2026-01-01')
  AND customer_id NOT IN (SELECT customer_id FROM applications WHERE applied_on >= '2026-01-01')
GROUP BY state;

-- Q6: How much of Luit's cash is out at the end of each month
WITH lent AS (
    SELECT strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS lent
    FROM loans
    GROUP BY month
), collected AS (
    SELECT strftime('%Y-%m', paid_on) AS month, SUM(amount_paid) AS collected
    FROM emis
    WHERE paid_on IS NOT NULL
    GROUP BY month
), both_sides AS (
    SELECT l.month, l.lent, COALESCE(c.collected, 0) AS collected
    FROM lent AS l
    LEFT JOIN collected AS c ON c.month = l.month
)
SELECT month, lent, collected,
       SUM(lent - collected) OVER (ORDER BY month) AS cash_out
FROM both_sides
ORDER BY month;

-- Q7: Loans with three missed instalments in a row
WITH steps AS (
    SELECT loan_id, emi_no, paid_on,
           LAG(paid_on, 1) OVER (PARTITION BY loan_id ORDER BY emi_no) AS one_before,
           LAG(paid_on, 2) OVER (PARTITION BY loan_id ORDER BY emi_no) AS two_before
    FROM emis
)
SELECT b.branch_name, COUNT(DISTINCT s.loan_id) AS loans
FROM steps AS s
JOIN loans AS l ON l.loan_id = s.loan_id
JOIN branches AS b ON b.branch_id = l.branch_id
WHERE s.emi_no >= 3
  AND s.paid_on IS NULL AND s.one_before IS NULL AND s.two_before IS NULL
GROUP BY b.branch_name
ORDER BY loans DESC;

-- Q8: Which branches hold most of the money still owed
WITH owed AS (
    SELECT b.branch_name, SUM(l.outstanding) AS outstanding
    FROM loans AS l
    JOIN branches AS b ON b.branch_id = l.branch_id
    GROUP BY b.branch_name
)
SELECT branch_name, outstanding,
       ROUND(100.0 * outstanding / SUM(outstanding) OVER (), 1) AS share_pct,
       ROUND(100.0 * SUM(outstanding) OVER (ORDER BY outstanding DESC) / SUM(outstanding) OVER (), 1) AS running_pct
FROM owed
ORDER BY outstanding DESC;
