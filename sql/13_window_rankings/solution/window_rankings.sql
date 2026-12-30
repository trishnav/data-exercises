-- Look at README.md for the details of each question.

-- Q1: The 10 biggest loans, numbered
SELECT loan_id, principal,
       ROW_NUMBER() OVER (ORDER BY principal DESC, loan_id) AS row_num
FROM loans
ORDER BY row_num
LIMIT 10;

-- Q2: Branches ranked by target, two ways
SELECT branch_name, monthly_target_lakh,
       RANK() OVER (ORDER BY monthly_target_lakh DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY monthly_target_lakh DESC) AS dense_rnk
FROM branches;

-- Q3: November 2026 loans ranked inside their branch
SELECT branch_id, loan_id, principal,
       RANK() OVER (PARTITION BY branch_id ORDER BY principal DESC) AS rnk
FROM loans
WHERE disbursed_on >= '2026-11-01'
  AND disbursed_on < '2026-12-01';

-- Q4: The second loan of every customer who came back
WITH numbered AS (
    SELECT customer_id, loan_id, disbursed_on,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY disbursed_on, loan_id) AS loan_no
    FROM loans
)
SELECT customer_id, loan_id, disbursed_on
FROM numbered
WHERE loan_no = 2;

-- Q5: The best month of each branch
WITH lent_per_month AS (
    SELECT branch_id, strftime('%Y-%m', disbursed_on) AS month, SUM(principal) AS total_lent
    FROM loans
    GROUP BY branch_id, month
),
ranked AS (
    SELECT branch_id, month, total_lent,
           RANK() OVER (PARTITION BY branch_id ORDER BY total_lent DESC) AS rnk
    FROM lent_per_month
)
SELECT b.branch_name, r.month, r.total_lent
FROM ranked AS r
JOIN branches AS b ON b.branch_id = r.branch_id
WHERE r.rnk = 1
ORDER BY b.branch_name;

-- Q6: The 3 biggest loans of 2026 in each branch
WITH ranked AS (
    SELECT branch_id, customer_id, principal,
           ROW_NUMBER() OVER (PARTITION BY branch_id ORDER BY principal DESC, loan_id) AS place
    FROM loans
    WHERE disbursed_on >= '2026-01-01'
)
SELECT b.branch_name, r.place, c.full_name, r.principal
FROM ranked AS r
JOIN branches AS b ON b.branch_id = r.branch_id
JOIN customers AS c ON c.customer_id = r.customer_id
WHERE r.place <= 3
ORDER BY b.branch_name, r.place;
