-- Look at README.md for the details of each question.

-- Q1: Loans bigger than the average loan
SELECT loan_id, principal
FROM loans
WHERE principal > (SELECT AVG(principal) FROM loans);

-- Q2: Customers with a loan from the Itanagar branch, using IN
SELECT customer_id, full_name
FROM customers
WHERE customer_id IN (SELECT customer_id FROM loans WHERE branch_id = 8);

-- Q3: How many customers never got a loan, using NOT IN
SELECT COUNT(*) AS customers
FROM customers
WHERE customer_id NOT IN (SELECT customer_id FROM loans);

-- Q4: Average number of loans per borrower
SELECT ROUND(AVG(loans), 2) AS avg_loans
FROM (
    SELECT customer_id, COUNT(*) AS loans
    FROM loans
    GROUP BY customer_id
) AS per_customer;

-- Q5: Each branch's average loan against the company average
SELECT b.branch_name,
       ROUND(AVG(l.principal), 0) AS avg_loan,
       ROUND(AVG(l.principal) - (SELECT AVG(principal) FROM loans), 0) AS difference
FROM loans AS l
JOIN branches AS b ON b.branch_id = l.branch_id
GROUP BY b.branch_id, b.branch_name;

-- Q6: The biggest loan of each branch
SELECT l.branch_id, l.loan_id, l.principal
FROM loans AS l
WHERE l.principal = (
    SELECT MAX(same.principal)
    FROM loans AS same
    WHERE same.branch_id = l.branch_id
);
