-- Look at README.md for the details of each question.

-- Q1: Branch names in capital letters
SELECT branch_id, UPPER(branch_name) AS sign FROM branches;

-- Q2: Applications in each month of 2026
SELECT strftime('%Y-%m', applied_on) AS month, COUNT(*) AS applications FROM applications WHERE applied_on >= '2026-01-01' GROUP BY month ORDER BY month;

-- Q3: The last day to pay without a fee
SELECT emi_id, due_date, date(due_date, '+7 days') AS last_day FROM emis WHERE due_date = '2026-11-05' AND paid_on IS NULL;

-- Q4: Average days to a decision for each channel
SELECT channel, ROUND(AVG(julianday(decided_on) - julianday(applied_on)), 1) AS avg_days FROM applications GROUP BY channel ORDER BY avg_days DESC;

-- Q5: First names for a message
SELECT customer_id, 'Hello ' || substr(full_name, 1, instr(full_name, ' ') - 1) AS greeting FROM customers WHERE city = 'Itanagar';

-- Q6: Applications on a weekend and on a weekday for each channel
SELECT channel,
  SUM(CASE WHEN strftime('%w', applied_on) IN ('0', '6') THEN 1 ELSE 0 END) AS weekend,
  SUM(CASE WHEN strftime('%w', applied_on) IN ('0', '6') THEN 0 ELSE 1 END) AS weekday
FROM applications
GROUP BY channel;

-- Q7: Are customers paying on time, month by month?
SELECT strftime('%Y-%m', due_date) AS month,
  COUNT(*) AS due,
  SUM(CASE WHEN paid_on IS NULL THEN 1 ELSE 0 END) AS unpaid,
  SUM(CASE WHEN julianday(paid_on) - julianday(due_date) > 7 THEN 1 ELSE 0 END) AS very_late,
  ROUND(100.0 * SUM(CASE WHEN paid_on IS NULL OR julianday(paid_on) - julianday(due_date) > 7 THEN 1 ELSE 0 END) / COUNT(*), 1) AS problem_percent
FROM emis
WHERE due_date >= '2026-01-01'
GROUP BY month
ORDER BY month;
