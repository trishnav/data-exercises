-- Look at README.md for the details of each question.

-- Q1: Create the officers table
CREATE TABLE officers (
  officer_id INTEGER PRIMARY KEY,
  officer_name TEXT NOT NULL,
  branch_id INTEGER
);

-- Q2: Create the visits table, with a foreign key to officers
CREATE TABLE visits (
  visit_id INTEGER PRIMARY KEY,
  officer_id INTEGER,
  loan_id INTEGER,
  visited_on TEXT,
  amount_collected INTEGER,
  FOREIGN KEY (officer_id) REFERENCES officers (officer_id)
);

-- Q3: Insert the three officers
INSERT INTO officers (officer_id, officer_name, branch_id)
VALUES
  (1, 'Bhaskar Kalita', 1),
  (2, 'Rimi Das', 2),
  (3, 'Tapan Boro', 4);

-- Q4: Insert two visits
INSERT INTO visits (visit_id, officer_id, loan_id, visited_on, amount_collected)
VALUES
  (1, 1, 18, '2026-10-01', 500),
  (2, 3, 999, '2026-10-01', 9999);

-- Q5: Move officer 2 to branch 3
UPDATE officers SET branch_id = 3 WHERE officer_id = 2;

-- Q6: Delete visit 2
DELETE FROM visits WHERE visit_id = 2;

-- Q7: This one is in load_csv.py


-- Q8: Visits and rupees collected for every officer
SELECT
  o.officer_name,
  COUNT(v.visit_id) AS visits,
  COALESCE(SUM(v.amount_collected), 0) AS collected
FROM officers AS o
LEFT JOIN visits AS v ON v.officer_id = o.officer_id
GROUP BY o.officer_id, o.officer_name
ORDER BY collected DESC;
