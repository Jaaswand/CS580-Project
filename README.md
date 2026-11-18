# CS 580 Join Algorithms

This project compares three ways to evaluate relational joins on the supplied CS 580 datasets. The Python implementations build a two-relation hash join, reduce a chain with backward semijoins before enumerating its rows (simplified Yannakakis), and materialize successive hash joins from left to right. Problem 6 compares the selective four-relation query with MySQL. Problems 1–6 have runnable implementations. Problem 7 currently contains the triangle-tail dataset only.

## Repository structure

| Path | Contents |
| --- | --- |
| `CS580_4line_student_datasets/data/` | Input relations and schema manifests for the hash join, random chain, selective chain, and triangle-tail datasets |
| `src/` | Join algorithms, schema-based data loading, timing, and comparison reporting |
| `scripts/` | One command-line runner per implemented problem |
| `mysql/` | Temporary table definitions, data loading statements, and the four-relation query for Problem 6 |
| `results/` | Recorded benchmark results in JSON and the complete Problem 1 join |
| `reports/` | Written algorithm explanations and analysis of the recorded runs |

## Setup

Run the commands below from the repository root. Problems 1–5 require only Python 3.7 or newer and its standard library. Check the interpreter with `python3 --version`.

Problem 6 also requires the `mysql` client on your PATH and a running MySQL server that supports `EXPLAIN ANALYZE` (tested with MySQL 8.1.0). Enable `local_infile` on the server. Use an account with permission to create the `cs580_problem6` database and temporary tables in it.

## Run the experiments

Each command prints a summary and writes the listed files under `results/`. A clone includes the original results. Rerunning a command replaces its result files with local measurements.

| Problem | Command | Generated files | Expected output rows |
| --- | --- | --- | ---: |
| 1 · Two-relation hash join | `python3 scripts/problem1_solve.py` | `problem1_join.txt`, `problem1_results.json` | 120,400 |
| 2 · Simplified Yannakakis | `python3 scripts/problem2_solve.py` | `problem2_results.json` | 193 random, 500 selective |
| 3 · Sequential hash join | `python3 scripts/problem3_solve.py` | `problem3_results.json` | 193 random, 500 selective |
| 4 · Compare joins on random data | `python3 scripts/problem4_solve.py` | `problem4_results.json` | 193 per algorithm |
| 5 · Compare joins on selective data | `python3 scripts/problem5_solve.py` | `problem5_results.json` | 500 per algorithm |
| 6 · MySQL on selective data | `python3 scripts/problem6_solve.py -u root -p` | `problem6_results.json` | 500 per execution |

For Problem 6, replace `root` with your MySQL account. The client prompts for its password. The runner executes the SQL files in one session, compares all five query results with both Python joins including duplicate counts, and saves the execution plan.

Python runners measure five complete in-memory joins with `perf_counter_ns()` and report the median. Loading, output comparison, and file writes occur outside the timer. MySQL uses server timestamps in microseconds around each full query and collects the execution plan separately. Row counts are reproducible on the supplied data. Timings depend on the machine and its load.
