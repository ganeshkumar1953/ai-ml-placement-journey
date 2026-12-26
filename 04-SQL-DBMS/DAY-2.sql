USE ai_ml_preparation;

ALTER TABLE candidate_skills 
RENAME COLUMN `ï»¿candidate_id` TO candidate_id;

-- DISTINCT = Remove duplicate result rows.
-- DISTINCT is used to select the unique values from the coloumn.
SELECT DISTINCT skill FROM candidate_skills;

-- Here, SQL returns unique combinations of candidate_id and skill, 
-- rather than unique values in each column independently.
SELECT DISTINCT candidate_id, skill FROM candidate_skills;
------------------------------------------------------------------------
-- LIMIT = To say how many rows to select.
SELECT * FROM ml_candidates LIMIT 2;
-- LIMIT is very useful in situations where we need to select top n people.
SELECT name, python_score FROM ml_candidates ORDER BY python_score DESC LIMIT 2;
-- removes top 2 and returns next 2
SELECT * FROM ml_candidates LIMIT 2 OFFSET 2;
-------------------------------------------------------------------------
-- LIKE = LIKE is used with WHERE to search for a specific pattern in text values.
-- SYNTAX : SELECT column_name
--          FROM table_name
--          WHERE column_name LIKE 'pattern';
-- LIKE = Pattern-based text searching.
-- % = Any number of characters.
-- _ = Exactly one character.

-- names starting with 'A'
SELECT name FROM ml_candidates WHERE name LIKE 'A%';
-- names ending with 'i'
SELECT name FROM ml_candidates WHERE name LIKE '%i';
-- names containing 'a' in them;
SELECT name FROM ml_candidates WHERE name LIKE '%a%';
-- containing a specific pattern like 'r_vi'
SELECT name FROM ml_candidates WHERE name LIKE 'r_vi';
-- pattern consisting of exactly 4 letters;
SELECT name FROM ml_candidates WHERE name LIKE '____';
--------------------------------------------------------------------
-- IN = IN is used to check whether a value matches any value in a specified list.
-- SYNTAX : SELECT column_name
--          FROM table_name
--          WHERE column_name IN (value1, value2, value3);

-- to select names which are in ('Ravi','Anjali','Priya')
SELECT name FROM ml_candidates WHERE name IN ('Ravi','Anjali','Priya');
-- same can be written using OR
SELECT * FROM ml_candidates WHERE name = 'Ravi' OR name = 'Priya' OR name = 'Anjali';
-- to select students with cgpa (8.0, 8.5, 9.1)
SELECT name, cgpa FROM ml_candidates WHERE cgpa IN (8.0, 8.5, 9.1);
---------------------------------------------------------------------
-- BETWEEN = BETWEEN is used to retrieve records whose values fall within a specified range.
-- SYNTAX : SELECT column_name
--          FROM table_name
--          WHERE column_name BETWEEN lower_value AND upper_value;

-- to select students in between range 8.0 AND 10.0
SELECT * FROM ml_candidates WHERE cgpa BETWEEN 8.0 AND 10.0 ORDER BY cgpa DESC;
-- to select students whose python score is in between 70 and 90
SELECT * FROM ml_candidates WHERE python_score BETWEEN 70 AND 90 ORDER BY python_score ASC;

-- 1. Retrieve all unique Python scores from the ml_candidates table.
SELECT DISTINCT python_score FROM ml_candidates;
-- 2. Retrieve only the first three records from the table.
SELECT * FROM ml_candidates LIMIT 3;
-- 3. Retrieve the names of candidates whose names start with A.
SELECT * FROM ml_candidates WHERE name LIKE 'A%';
-- 4. Retrieve all candidates whose names end with i.
SELECT * FROM ml_candidates WHERE name LIKE '%i';
-- 5. Retrieve all candidates whose names contain the letter a.
SELECT * FROM ml_candidates WHERE name LIKE '%A%';
-- 6. Retrieve the details of candidates named Ravi, Priya, and Kiran.
SELECT * FROM ml_candidates WHERE name IN ('Ravi', 'Priya', 'Kiran');
-- 7. Retrieve the names and Python scores of candidates whose Python scores are between 75 and 90.
SELECT name, python_score FROM ml_candidates WHERE python_score BETWEEN 75 AND 90;
-- 8. Retrieve the top two candidates based on CGPA.
SELECT * FROM ml_candidates ORDER BY cgpa DESC LIMIT 2;
-- 9. Retrieve unique SQL scores in descending order.
SELECT DISTINCT sql_score FROM ml_candidates ORDER BY sql_score DESC;
-- 10. Retrieve candidates named Ravi, Arjun, and Anjali. Display their names and CGPA, sorted by CGPA from highest to lowest.
SELECT name, cgpa FROM ml_candidates WHERE name IN ('Ravi', 'Arjun', 'Anjali') ORDER BY cgpa DESC;
-- 11. Retrieve candidates whose names start with A, displaying their names and Python scores. Arrange the results in descending order.
SELECT name, python_score FROM ml_candidates WHERE name LIKE 'A%' ORDER BY python_score DESC;
-- 12. Retrieve the names and CGPA of candidates whose CGPA is between 8.0 and 9.1. Display only the first two results.
SELECT name, cgpa FROM ml_candidates WHERE cgpa BETWEEN 8.0 AND 9.1 LIMIT 2;
-- 13. Retrieve candidates named Ravi, Priya, Anjali, and Arjun whose Python scores are between 80 and 95. 
--     Display their names and scores in descending order, showing only the top two.
SELECT * FROM ml_candidates WHERE name IN ('Ravi', 'Anjali', 'Priya', 'Arjun') AND python_score BETWEEN 80 AND 95 ORDER BY python_score DESC LIMIT 2;