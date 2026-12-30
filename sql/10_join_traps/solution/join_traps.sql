-- Look at README.md for the details of each question.

-- Q1: Rows after the join, and how many different loans they hold
SELECT COUNT(*) AS joined_rows, COUNT(DISTINCT l.loan_id) AS different_loans
FROM loans AS l
JOIN emis AS e ON e.loan_id = l.loan_id;

-- Q2: One row per loan with the EMI money received
SELECT l.loan_id, l.principal, SUM(e.amount_paid) AS received
FROM loans AS l
JOIN emis AS e ON e.loan_id = l.loan_id
GROUP BY l.loan_id, l.principal;

-- Q3: Total principal of the loans that have at least one EMI
SELECT SUM(principal) AS total_principal
FROM loans
WHERE loan_id IN (SELECT loan_id FROM emis);

-- Q4: Applications and loans per customer, for customers with 3 or more applications
SELECT a.customer_id,
       COUNT(DISTINCT a.app_id) AS applications,
       COUNT(DISTINCT l.loan_id) AS loans
FROM applications AS a
LEFT JOIN loans AS l ON l.customer_id = a.customer_id
GROUP BY a.customer_id
HAVING COUNT(DISTINCT a.app_id) >= 3;

-- Q5: Money lent and money received per branch
SELECT b.branch_name, SUM(l.principal) AS lent, SUM(p.received) AS received
FROM loans AS l
JOIN branches AS b ON b.branch_id = l.branch_id
LEFT JOIN (
    SELECT loan_id, SUM(amount_paid) AS received
    FROM emis
    GROUP BY loan_id
) AS p ON p.loan_id = l.loan_id
GROUP BY b.branch_id, b.branch_name
ORDER BY lent DESC;
