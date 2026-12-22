SHOW databases;
CREATE database ai_ml_preparation;
USE ai_ml_preparation;
SHOW tables;
-- Retrieve all columns and all records from ml_candidates
SELECT * FROM ml_candidates;
-- Retrieve only the name and cgpa columns
SELECT name, cgpa from ml_candidates;
-- Retrieve the candidate_id, name, and python_score columns.
SELECT ï»¿candidate_id, name, python_score from ml_candidates;
-- Retrieve all details of candidates whose CGPA is greater than 8.0.
SELECT * FROM ml_candidates WHERE cgpa > 8.0;
-- Retrieve the names of candidates whose Python score is less than 80.
SELECT name FROM ml_candidates WHERE python_score < 80;
-- Retrieve the name and SQL score of the candidate whose name is Priya.
SELECT name, sql_score FROM ml_candidates WHERE name = 'priya';
-- Retrieve all details of candidates whose SQL score is not equal to 55.
SELECT * FROM ml_candidates WHERE sql_score = 55;
-- Display all candidates sorted by Python score in ascending order.
SELECT * FROM ml_candidates ORDER BY python_score ASC;
-- Display the names and CGPA of candidates sorted from highest to lowest CGPA.
SELECT * FROM ml_candidates ORDER BY cgpa DESC;
-- Display candidate names and SQL scores sorted from lowest to highest SQL score.
SELECT name, sql_score FROM ml_candidates ORDER BY sql_score ASC;
-- Retrieve the names and Python scores of candidates whose Python score is greater than 80. Sort the results in descending order.
SELECT name, python_score FROM ml_candidates WHERE python_score > 80 ORDER BY python_score DESC;
-- Retrieve the names and CGPA of candidates whose CGPA is at least 8.0. Sort them in ascending order of CGPA.
SELECT name, cgpa FROM ml_candidates WHERE cgpa >= 8.0 ORDER BY cgpa ASC;
-- Retrieve the names and SQL scores of candidates whose SQL score is greater than or equal to 75. Sort the results from highest to lowest SQL score.
SELECT name, sql_score FROM ml_candidates WHERE sql_score >= 75 ORDER BY sql_score DESC;
-- Retrieve all details of candidates whose Python score is below 90. Sort them in descending order of Python score.
SELECT * FROM ml_candidates WHERE python_score < 90 ORDER BY python_score DESC;
