-- Look at README.md for the details of each question.

-- Q1: Running total of the loans of November 2026
SELECT loan_id, disbursed_on, principal,
       SUM(principal) OVER (ORDER BY disbursed_on, loan_id) AS running_total
FROM loans
WHERE disbursed_on >= '2026-11-01'
  AND disbursed_on < '2026-12-01'
ORDER BY disbursed_on, loan_id;

-- Q2: Each branch's share of all the money lent
WITH lent_per_branch AS (
    SELECT branch_id, SUM(principal) AS total_lent
    FROM loans
    GROUP BY branch_id
)
SELECT b.branch_name, t.total_lent,
       ROUND(100.0 * t.total_lent / SUM(t.total_lent) OVER (), 1) AS share_pct
FROM lent_per_branch AS t
JOIN branches AS b ON b.branch_id = t.branch_id
ORDER BY t.total_lent DESC;

-- Q3: Money lent per month in 2026, and so far in the year
WITH lent_per_month AS (
    SELECT strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS total_lent
    FROM loans
    WHERE disbursed_on >= '2026-01-01'
    GROUP BY month
)
SELECT month, total_lent, SUM(total_lent) OVER (ORDER BY month) AS year_so_far
FROM lent_per_month
ORDER BY month;

-- Q4: Change from the month before
WITH lent_per_month AS (
    SELECT strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS total_lent
    FROM loans
    GROUP BY month
),
with_previous AS (
    SELECT month, total_lent, LAG(total_lent) OVER (ORDER BY month) AS previous
    FROM lent_per_month
)
SELECT month, total_lent,
       total_lent - previous AS change,
       ROUND(100.0 * (total_lent - previous) / previous, 1) AS change_pct
FROM with_previous
ORDER BY month;

-- Q5: Three-month moving average
WITH lent_per_month AS (
    SELECT strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS total_lent
    FROM loans
    GROUP BY month
)
SELECT month, total_lent,
       ROUND(AVG(total_lent) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 0) AS avg_3_months
FROM lent_per_month
ORDER BY month;

-- Q6: The month each branch passed 50 lakh in 2026
WITH lent_per_month AS (
    SELECT branch_id, strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS total_lent
    FROM loans
    WHERE disbursed_on >= '2026-01-01'
    GROUP BY branch_id, month
),
running AS (
    SELECT branch_id, month,
           SUM(total_lent) OVER (PARTITION BY branch_id ORDER BY month) AS year_so_far
    FROM lent_per_month
),
passed AS (
    SELECT branch_id, month, year_so_far,
           ROW_NUMBER() OVER (PARTITION BY branch_id ORDER BY month) AS month_no
    FROM running
    WHERE year_so_far >= 5000000
)
SELECT b.branch_name, p.month, p.year_so_far
FROM passed AS p
JOIN branches AS b ON b.branch_id = p.branch_id
WHERE p.month_no = 1
ORDER BY p.month, b.branch_name;
