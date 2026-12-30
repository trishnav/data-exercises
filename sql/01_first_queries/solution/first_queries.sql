-- Look at README.md for the details of each question.

-- Q1: Every column and every row of the branches table
SELECT * FROM branches;

-- Q2: The name and state of each branch, in that order
SELECT branch_name, state FROM branches;

-- Q3: The name, city and monthly income of every customer
SELECT full_name, city, monthly_income FROM customers;

-- Q4: The number of customers, in a column called customers
SELECT COUNT(*) AS customers FROM customers;
