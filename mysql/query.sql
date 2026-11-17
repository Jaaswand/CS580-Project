-- Problem 6: the 4-line join in MySQL.

USE cs580;

-- Count only: good for timing the join without shipping a big result set to
-- the client. This should match the output size from Problems 2 and 3.
SELECT COUNT(*) AS out_size
FROM R1
JOIN R2 ON R1.a2 = R2.a2
JOIN R3 ON R2.a3 = R3.a3
JOIN R4 ON R3.a4 = R4.a4;

-- The full result (A1..A5). Use LIMIT while developing so you do not dump
-- everything to the terminal.
-- SELECT R1.a1, R1.a2, R2.a3, R3.a4, R4.a5
-- FROM R1
-- JOIN R2 ON R1.a2 = R2.a2
-- JOIN R3 ON R2.a3 = R3.a3
-- JOIN R4 ON R3.a4 = R4.a4
-- LIMIT 20;

-- Execution plan + measured per-operator time (MySQL 8.0.18+).
EXPLAIN ANALYZE
SELECT COUNT(*)
FROM R1
JOIN R2 ON R1.a2 = R2.a2
JOIN R3 ON R2.a3 = R3.a3
JOIN R4 ON R3.a4 = R4.a4;

-- Consistent timing: run a few times and read the server-side time rather than
-- wall clock at the client.
SET profiling = 1;
SELECT COUNT(*) FROM R1
JOIN R2 ON R1.a2 = R2.a2
JOIN R3 ON R2.a3 = R3.a3
JOIN R4 ON R3.a4 = R4.a4;
SHOW PROFILES;
