-- The SQL behind every number on the page. Run on data/luit/luit.db.

-- N1: Lent in October and November 2026, number of loans, average loan
SELECT strftime('%Y-%m', disbursed_on) AS month,
       SUM(principal) AS lent,
       COUNT(*) AS loans,
       ROUND(1.0 * SUM(principal) / COUNT(*)) AS average_loan
FROM loans
WHERE disbursed_on >= '2026-10-01' AND disbursed_on < '2026-12-01'
GROUP BY month
ORDER BY month;

-- N2: The target of all branches for one month, in lakh
SELECT SUM(monthly_target_lakh) AS target_lakh FROM branches;

-- N3: Lending in November against target, by branch
SELECT b.branch_name,
       b.monthly_target_lakh AS target_lakh,
       ROUND(COALESCE(SUM(l.principal), 0) / 100000.0, 2) AS lent_lakh,
       ROUND(COALESCE(SUM(l.principal), 0) / 100000.0 - b.monthly_target_lakh, 2) AS gap_lakh
FROM branches b
LEFT JOIN loans l
       ON l.branch_id = b.branch_id
      AND l.disbursed_on >= '2026-11-01' AND l.disbursed_on < '2026-12-01'
GROUP BY b.branch_id
ORDER BY gap_lakh;

-- N4: Lending by month
SELECT strftime('%Y-%m', disbursed_on) AS month, ROUND(SUM(principal) / 100000.0, 2) AS lent_lakh
FROM loans
GROUP BY month
ORDER BY month;

-- N5: Unpaid EMI money by branch, for all EMIs due so far
SELECT b.branch_name,
       SUM(e.amount_due) - SUM(e.amount_paid) AS unpaid,
       ROUND(100.0 * (SUM(e.amount_due) - SUM(e.amount_paid)) / SUM(e.amount_due), 2) AS unpaid_share
FROM emis e
JOIN loans l ON l.loan_id = e.loan_id
JOIN branches b ON b.branch_id = l.branch_id
GROUP BY b.branch_id
ORDER BY unpaid DESC;

-- N6: Unpaid EMI money in total
SELECT SUM(amount_due) - SUM(amount_paid) AS unpaid,
       ROUND(100.0 * (SUM(amount_due) - SUM(amount_paid)) / SUM(amount_due), 2) AS unpaid_share
FROM emis;

-- N7: Lent in the calendar year 2026, January to November
SELECT SUM(principal) AS lent_this_year FROM loans
WHERE disbursed_on >= '2026-01-01' AND disbursed_on < '2026-12-01';
