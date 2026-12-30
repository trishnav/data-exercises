-- Look at README.md for the details of each question.

-- Q1: How many phone loans are above 20,000 rupees
SELECT COUNT(*) AS loans
FROM loans
WHERE product = 'phone' AND principal > 20000;

-- Q2: The second highest monthly income
SELECT MAX(monthly_income) AS second_highest
FROM customers
WHERE monthly_income < (SELECT MAX(monthly_income) FROM customers);

-- Q3: Customers who may be in the book twice
SELECT full_name, city, COUNT(*) AS copies
FROM customers
GROUP BY full_name, city
HAVING COUNT(*) > 1;

-- Q4: Popular loan lengths with small loans
SELECT tenure_months, COUNT(*) AS loans, ROUND(AVG(principal)) AS average_loan
FROM loans
GROUP BY tenure_months
HAVING COUNT(*) >= 100 AND AVG(principal) < 70000;

-- Q5: Share of dropped applications for each product
SELECT product,
       ROUND(100.0 * SUM(CASE WHEN status = 'dropped' THEN 1 ELSE 0 END) / COUNT(*), 1) AS dropped_pct
FROM applications
GROUP BY product;

-- Q6: Borrowers who live in one state and borrowed in another
SELECT COUNT(DISTINCT c.customer_id) AS customers
FROM loans AS l
JOIN customers AS c ON c.customer_id = l.customer_id
JOIN branches AS b ON b.branch_id = l.branch_id
WHERE c.state <> b.state;

-- Q7: Cities with customers and no branch
SELECT c.city, COUNT(*) AS customers
FROM customers AS c
LEFT JOIN branches AS b ON b.branch_name = c.city
WHERE b.branch_id IS NULL
GROUP BY c.city
ORDER BY customers DESC;

-- Q8: How much of the money people ask for do we lend
SELECT l.product,
       COUNT(*) AS loans,
       SUM(CASE WHEN l.principal < a.amount_asked THEN 1 ELSE 0 END) AS cut_loans,
       ROUND(100.0 * SUM(l.principal) / SUM(a.amount_asked), 1) AS lent_pct
FROM loans AS l
JOIN applications AS a ON a.app_id = l.app_id
GROUP BY l.product
ORDER BY lent_pct;
