-- Look at README.md for the details of each question.

-- Q1: Branches that lent more than 1 crore in total
WITH lent_per_branch AS (
    SELECT branch_id, SUM(principal) AS total_lent
    FROM loans
    GROUP BY branch_id
)
SELECT b.branch_name, t.total_lent
FROM lent_per_branch AS t
JOIN branches AS b ON b.branch_id = t.branch_id
WHERE t.total_lent > 10000000;

-- Q2: How many customers have 1 loan, 2 loans, and so on
WITH loans_per_customer AS (
    SELECT customer_id, COUNT(*) AS loans
    FROM loans
    GROUP BY customer_id
)
SELECT loans, COUNT(*) AS customers
FROM loans_per_customer
GROUP BY loans
ORDER BY loans;

-- Q3: Applications, loans and success rate per channel
WITH application_result AS (
    SELECT a.app_id, a.channel, l.loan_id
    FROM applications AS a
    LEFT JOIN loans AS l ON l.app_id = a.app_id
),
channel_counts AS (
    SELECT channel, COUNT(*) AS applications, COUNT(loan_id) AS loans
    FROM application_result
    GROUP BY channel
)
SELECT channel, applications, loans, ROUND(100.0 * loans / applications, 1) AS loan_pct
FROM channel_counts
ORDER BY loan_pct DESC;

-- Q4: First EMI missed, per branch
WITH first_emi AS (
    SELECT l.branch_id, e.loan_id, e.paid_on
    FROM emis AS e
    JOIN loans AS l ON l.loan_id = e.loan_id
    WHERE e.emi_no = 1
),
missed_per_branch AS (
    SELECT branch_id,
           COUNT(*) AS first_emis,
           SUM(CASE WHEN paid_on IS NULL THEN 1 ELSE 0 END) AS missed
    FROM first_emi
    GROUP BY branch_id
)
SELECT b.branch_name, m.first_emis, m.missed,
       ROUND(100.0 * m.missed / m.first_emis, 1) AS missed_pct
FROM missed_per_branch AS m
JOIN branches AS b ON b.branch_id = m.branch_id;

-- Q5: Customers with 2 or more loans who also have unpaid EMIs
WITH repeat_borrowers AS (
    SELECT customer_id, COUNT(*) AS loans
    FROM loans
    GROUP BY customer_id
    HAVING COUNT(*) >= 2
),
unpaid_per_customer AS (
    SELECT l.customer_id, SUM(e.amount_due) AS unpaid_amount
    FROM emis AS e
    JOIN loans AS l ON l.loan_id = e.loan_id
    WHERE e.paid_on IS NULL
    GROUP BY l.customer_id
)
SELECT c.customer_id, c.full_name, r.loans, u.unpaid_amount
FROM repeat_borrowers AS r
JOIN unpaid_per_customer AS u ON u.customer_id = r.customer_id
JOIN customers AS c ON c.customer_id = r.customer_id
ORDER BY u.unpaid_amount DESC, c.customer_id;
