-- Look at README.md for the details of each question.

-- Q1: The total amount lent
SELECT SUM(principal) AS total_lent FROM loans;

-- Q2: Applications from each channel
SELECT channel, COUNT(*) AS applications FROM applications GROUP BY channel;

-- Q3: Average income for each occupation
SELECT occupation, ROUND(AVG(monthly_income)) AS avg_income FROM customers GROUP BY occupation ORDER BY avg_income DESC;

-- Q4: Customers with and without a score in each state
SELECT state, COUNT(*) AS customers, COUNT(bureau_score) AS with_score, COUNT(*) - COUNT(bureau_score) AS without_score FROM customers GROUP BY state;

-- Q5: A price list from real loans
SELECT product, COUNT(*) AS loans, MIN(principal) AS smallest, MAX(principal) AS largest, ROUND(AVG(annual_rate), 2) AS avg_rate FROM loans GROUP BY product;

-- Q6: Loans for each branch and product
SELECT branch_id, product, COUNT(*) AS loans, SUM(principal) AS lent FROM loans GROUP BY branch_id, product ORDER BY branch_id, lent DESC;

-- Q7: How much money is still out, by branch
SELECT branch_id, SUM(principal) AS lent, SUM(outstanding) AS still_out, ROUND(100.0 * SUM(outstanding) / SUM(principal), 1) AS still_out_percent FROM loans GROUP BY branch_id ORDER BY still_out_percent DESC;
