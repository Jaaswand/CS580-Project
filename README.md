# CS 580 — Query Processing on Database Systems

This project implements and evaluates all seven assignment problems on the supplied integer relations. Problems 1–3 build the join algorithms. Problems 4–6 compare them on four-relation chains and in MySQL. Problem 7 evaluates three algorithms on a cyclic query consisting of a triangle and a seven-edge tail.

## Results by problem

Each report explains the method and interprets the corresponding measurements. Times below are medians of five runs.

| Problem and report | Implementation | Recorded outcome | Results |
| --- | --- | --- | --- |
| [1 · Two-relation hash join](reports/problem1_report.md) | [Hash join](src/hash_join.py) | Two 1,000-row inputs produced 120,400 triples in 7.654 ms. | [All triples](results/problem1_join.txt) · [Timing](results/problem1_results.json) |
| [2 · Simplified Yannakakis](reports/problem2_report.md) | [Line join](src/line_join.py) · [Semijoin](src/semijoin.py) | Backward reduction followed by enumeration returned 193 rows on the random chain and 500 on the selective chain. | [Timing and reduced sizes](results/problem2_results.json) |
| [3 · Sequential join](reports/problem3_report.md) | [Left-to-right hash joins](src/sequential_join.py) | Reusing Problem 1 at each step returned the same row counts. The largest selective intermediate contained 2,025,500 rows. | [Timing and intermediate sizes](results/problem3_results.json) |
| [4 · Random chain](reports/problem4_report.md) | [Python comparison](src/comparison.py) | Both algorithms returned the same 193 tuples. Sequential join took 1.481 ms and simplified Yannakakis took 2.548 ms. | [Comparison](results/problem4_results.json) |
| [5 · Selective chain](reports/problem5_report.md) | [Python comparison](src/comparison.py) | Both returned the same 500 tuples. Reduction brought the runtime to 2.898 ms versus 2,589.094 ms for sequential join. | [Comparison](results/problem5_results.json) |
| [6 · Selective chain in MySQL](reports/problem6_report.md) | [SQL query](mysql/query.sql) · [Runner](scripts/problem6_solve.py) | MySQL returned the same 500 tuples in 1,250.738 ms. Its plan produced two intermediates of about 2.03 million rows each. | [Timing and execution plan](results/problem6_results.json) |
| [7 · Triangle with a tail](reports/problem7_report.md) | [GenericJoin](src/generic_join.py) · [GHW](src/ghw_join.py) · [FHW](src/fhw_join.py) | All three returned the same 36 tuples. Median times were 709.650 ms, 3.813 ms, and 0.643 ms, respectively. | [Timings and bag sizes](results/problem7_results.json) |

## Reproduce the experiments

Run these commands from the repository root with Python 3.7 or later. The Python code uses only the standard library. The [dataset directory](CS580_4line_student_datasets/data/) contains the relation files and schema manifests. Each input line contains two space-separated integers.

```sh
python3 scripts/problem1_solve.py
python3 scripts/problem2_solve.py
python3 scripts/problem3_solve.py
python3 scripts/problem4_solve.py
python3 scripts/problem5_solve.py
python3 scripts/problem7_solve.py
```

Problem 6 also requires a running MySQL server with `EXPLAIN ANALYZE` support, the `mysql` client on your PATH, and server-side `local_infile` enabled. The recorded run used MySQL 8.1.0. Use an account that can create the project database and temporary tables. Replace `root` below with that account and enter its password when prompted.

```sh
python3 scripts/problem6_solve.py -u root -p
```

The [SQL scripts](mysql/) define four session-local tables, load the Problem 5 data, and execute the join. The runner checks each MySQL result against both Python implementations and saves the execution plan.

## Timing and output

The [runners](scripts/) write measurements to [results](results/) and print a summary. Rerunning a problem replaces its output files. The [reports](reports/) describe the recorded runs in this repository.

The recorded Problem 4 and 5 comparisons alternated the two algorithms in each of five rounds. The current runner completes five simplified Yannakakis trials followed by five sequential join trials.

Python timings include index construction and in-memory output materialization. Input loading, validation, and file writes occur outside the timed interval. MySQL timings bracket the full query with server timestamps and include returning its rows. Setup and the separate execution-plan run occur outside that interval. Runtimes vary by machine, and MySQL can choose a different join order on a subsequent run.
