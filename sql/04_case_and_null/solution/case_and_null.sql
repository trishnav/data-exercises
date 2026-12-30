-- Look at README.md for the details of each question.

-- Q1: How much of each loan is paid back, at branch 8
SELECT loan_id, principal, outstanding, principal - outstanding AS repaid FROM loans WHERE branch_id = 8;

-- Q2: The percent of each loan that is paid back, at branch 4
SELECT loan_id, ROUND(100.0 * (principal - outstanding) / principal, 1) AS repaid_percent FROM loans WHERE branch_id = 4;

-- Q3: Customers with no bureau score
SELECT customer_id, full_name, occupation FROM customers WHERE bureau_score IS NULL;

-- Q4: Decision date of each application at branch 8, with no empty cells
SELECT app_id, status, COALESCE(decided_on, 'no decision') AS decision FROM applications WHERE branch_id = 8;

-- Q5: A score band for each customer in Tezpur
SELECT customer_id, bureau_score,
  CASE
    WHEN bureau_score IS NULL THEN 'no score'
    WHEN bureau_score >= 750 THEN 'strong'
    WHEN bureau_score >= 650 THEN 'fair'
    ELSE 'weak'
  END AS band
FROM customers
WHERE city = 'Tezpur';

-- Q6: Number of customers who can't get the fast loan
SELECT COUNT(*) AS not_ready FROM customers WHERE bureau_score < 700 OR bureau_score IS NULL;

-- Q7: The call list for unpaid November EMIs
SELECT emi_id, loan_id, amount_due,
  ROUND(amount_due * 0.02, 2) AS late_fee,
  CASE WHEN amount_due >= 5000 THEN 'call' ELSE 'message' END AS action
FROM emis
WHERE due_date = '2026-11-05' AND paid_on IS NULL
ORDER BY amount_due DESC, emi_id;
