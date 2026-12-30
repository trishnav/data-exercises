-- Look at README.md for the details of each question.

-- Q1: Branches from the oldest to the newest
SELECT branch_name, opened_on FROM branches ORDER BY opened_on;

-- Q2: The different occupations, A to Z
SELECT DISTINCT occupation FROM customers ORDER BY occupation;

-- Q3: The five customers with the highest income
SELECT customer_id, full_name, monthly_income FROM customers ORDER BY monthly_income DESC LIMIT 5;

-- Q4: Each different pair of state and city
SELECT DISTINCT state, city FROM customers ORDER BY state, city;

-- Q5: The ten newest loans
SELECT loan_id, disbursed_on, principal FROM loans ORDER BY disbursed_on DESC, loan_id DESC LIMIT 10;

-- Q6: The number of different customers who have a loan
SELECT COUNT(DISTINCT customer_id) AS borrowers FROM loans;

-- Q7: The second ten largest balances at branch 1
SELECT loan_id, customer_id, outstanding FROM loans WHERE branch_id = 1 ORDER BY outstanding DESC, loan_id LIMIT 10 OFFSET 10;
