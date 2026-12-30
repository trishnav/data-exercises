-- The same answers in SQL, so you can compare them with your measures.
-- Run each query on data/luit/luit.db.

-- Q1
SELECT COUNT(*) FROM loans;

-- Q2
SELECT SUM(l.principal)
FROM loans l JOIN branches b ON b.branch_id = l.branch_id
WHERE b.branch_name = 'Tezpur';

-- Q3
SELECT ROUND(1.0 * SUM(principal) / COUNT(*)) FROM loans WHERE product = 'phone';

-- Q4
SELECT ROUND(100.0 * SUM(status = 'approved') / COUNT(*), 2)
FROM applications WHERE channel = 'app';

-- Q5
SELECT SUM(l.principal)
FROM loans l JOIN branches b ON b.branch_id = l.branch_id
WHERE b.state = 'Assam' AND l.product = 'bike';

-- Q6
SELECT SUM(principal) FROM loans
WHERE disbursed_on BETWEEN '2026-01-01' AND '2026-06-30';

-- Q7
WITH m AS (
  SELECT SUM(CASE WHEN disbursed_on LIKE '2026-06%' THEN principal END) AS june,
         SUM(CASE WHEN disbursed_on LIKE '2026-05%' THEN principal END) AS may
  FROM loans
)
SELECT ROUND(100.0 * (june - may) / may, 1) FROM m;

-- Q8
SELECT b.branch_name
FROM loans l JOIN branches b ON b.branch_id = l.branch_id
WHERE b.opened_on < '2026-01-01'
GROUP BY b.branch_name
ORDER BY SUM(CASE WHEN disbursed_on LIKE '2026-11%' THEN principal ELSE 0 END)
       - SUM(CASE WHEN disbursed_on LIKE '2026-10%' THEN principal ELSE 0 END)
LIMIT 1;
