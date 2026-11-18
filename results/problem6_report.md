# Problem 6 — Selective four-relation join in MySQL

We used MySQL 8.1.0 with four session-local InnoDB tables and no explicit
indexes. Each table loaded 5,000 rows. We selected all five output columns
and compared the frequency of every tuple against both Python joins.
All five MySQL executions produced the same 500 tuples as both Python
implementations.

| Implementation | Median of five executions |
|---|---:|
| Problem 2, simplified Yannakakis | 2.898 ms |
| Problem 3, sequential hash join | 2,589.094 ms |
| Problem 6, MySQL | 1,250.738 ms |

In absolute milliseconds, MySQL was slightly closer to Problem 2. Its
distance from Problem 2 was 1,247.840 ms and its distance from Problem 3
was 1,338.356 ms. In relative terms MySQL took about 432 times as long
as Problem 2, while Problem 3 took about 2.07 times as long as MySQL.

The execution plan explains the relative comparison. MySQL scanned the
tables and used three inner hash joins in the order R1–R2, then R3,
then R4. EXPLAIN ANALYZE showed about 2.03 million rows after each of
the first two joins and 500 after the last. Thus MySQL did the same
large prefix joins as Problem 3. Problem 2 pruned those dead ends before
enumeration. MySQL's execution engine processed the large joins faster
than the Python implementation in this experiment. The measured plan
establishes the join order and cardinalities. Allocation and copying
costs were not measured separately.

We measured elapsed time using microsecond-resolution server timestamps
immediately before and after each full SELECT in one client session.
This includes statement handling and returning the rows to the client.
We excluded setup, file loading, Python verification, and the separate
EXPLAIN ANALYZE execution. The Python times come from the Problem 5
in-memory benchmarks. Raw timings and the actual plan are in
`results/problem6_results.json`.

## Reproduce the experiment

From the repository root, with a running local MySQL server that allows
LOCAL INFILE, run the following. The client prompts for the MySQL account
password. The account needs permission to create the project database
and temporary tables. The script creates the tables, loads all four files,
times five queries, checks the full outputs, and saves the plan.

```sh
python3 scripts/problem6_solve.py -u root -p
```

To run the SQL interactively, start the client from the repository root
and keep the same session throughout. Temporary tables last for one
connection. The project database is created if needed.

```sh
mysql --local-infile=1 -u root -p
```

```sql
SOURCE mysql/create_tables.sql
SOURCE mysql/load_data.sql
SELECT (SELECT COUNT(*) FROM R1), (SELECT COUNT(*) FROM R2),
       (SELECT COUNT(*) FROM R3), (SELECT COUNT(*) FROM R4);
SOURCE mysql/query.sql
EXPLAIN ANALYZE
SELECT R1.a1, R1.a2, R2.a3, R3.a4, R4.a5
FROM R1
JOIN R2 ON R1.a2 = R2.a2
JOIN R3 ON R2.a3 = R3.a3
JOIN R4 ON R3.a4 = R4.a4;
```
