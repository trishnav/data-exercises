-- Look at README.md for the details of each question.

-- Q1: Customers called Boro in a city that starts with jor
SELECT full_name, city
FROM customers
WHERE LOWER(full_name) LIKE '%boro%' AND LOWER(city) LIKE 'jor%';

-- Q2: Loans given in each month
SELECT strftime('%Y-%m', disbursed_on) AS month, COUNT(*) AS loans
FROM loans
GROUP BY strftime('%Y-%m', disbursed_on)
ORDER BY month;

-- Q3: Instalments paid more than 60 days late
SELECT loan_id, julianday(paid_on) - julianday(due_date) AS days_late
FROM emis
WHERE julianday(paid_on) - julianday(due_date) > 60
ORDER BY loan_id;

-- Q4: Percentage of loans fully repaid, for each product
SELECT product, ROUND(100.0 * SUM(CASE WHEN outstanding = 0 THEN 1 ELSE 0 END) / COUNT(*), 1) AS repaid_pct
FROM loans
GROUP BY product
ORDER BY repaid_pct DESC;

-- Q5: Create the index emis_loan_id
CREATE INDEX emis_loan_id ON emis (loan_id);
