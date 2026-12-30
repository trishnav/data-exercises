-- Look at README.md for the details of each question.

-- Q1: Every column of the branches in Assam
SELECT * FROM branches WHERE state = 'Assam';

-- Q2: Name and monthly income of customers who earn at least 60,000
SELECT full_name, monthly_income FROM customers WHERE monthly_income >= 60000;

-- Q3: Phone loan applications made through the app
SELECT app_id, amount_asked FROM applications WHERE product = 'phone' AND channel = 'app';

-- Q4: Customers in Jorhat, Tezpur or Sivasagar
SELECT full_name, city FROM customers WHERE city IN ('Jorhat', 'Tezpur', 'Sivasagar');

-- Q5: Loans paid out in October 2026
SELECT loan_id, product, principal FROM loans WHERE disbursed_on BETWEEN '2026-10-01' AND '2026-10-31';

-- Q6: Customers whose surname is Das
SELECT customer_id, full_name, city FROM customers WHERE full_name LIKE '% Das';

-- Q7: Unusually large requests at branch 1 since July 2026
SELECT app_id, product, amount_asked, status
FROM applications
WHERE branch_id = 1
  AND applied_on >= '2026-07-01'
  AND ((product = 'phone' AND amount_asked > 28000)
    OR (product = 'personal' AND amount_asked > 120000));
