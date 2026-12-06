# CS 580 - Query Processing on Database Systems

This project implements and evaluates all seven assignment problems using the supplied integer-relation datasets.

Problems 1-3 implement the core join algorithms. Problems 4-6 compare their behavior on four-relation line joins and against MySQL. Problem 7 evaluates GenericJoin, generalized hypertree decomposition, and fractional hypertree decomposition on a cyclic query consisting of a triangle followed by a seven-edge tail.

[Read the complete project report (PDF)](CS580_Report.pdf) · [Team contributions and AI usage disclosure](AI_USAGE_DISCLOSURE.md)

## Results by problem

Each report explains the implementation, correctness, complexity, and experimental results. Reported times are medians of five runs.

| Problem and report | Implementation | Recorded outcome | Results |
| --- | --- | --- | --- |
| [1 · Two-relation hash join](reports/problem1_report.md) | [Hash join](src/hash_join.py) | Two 1,000-row inputs produced 120,400 triples in 7.654 ms. | [All triples](results/problem1_join.txt) · [Timing](results/problem1_results.json) |
| [2 · Simplified Yannakakis](reports/problem2_report.md) | [Line join](src/line_join.py) · [Semijoin](src/semijoin.py) | Backward semijoin reduction followed by enumeration returned 193 rows on the random chain and 500 rows on the selective chain. | [Timing and reduced sizes](results/problem2_results.json) |
| [3 · Sequential join](reports/problem3_report.md) | [Left-to-right hash joins](src/sequential_join.py) | Reusing Problem 1 at each stage returned the same final results, but the selective dataset created intermediates as large as 2,025,500 rows. | [Timing and intermediate sizes](results/problem3_results.json) |
| [4 · Random chain](reports/problem4_report.md) | [Python comparison](src/comparison.py) | Both algorithms returned the same 193 tuples. Sequential join took 1.481 ms and simplified Yannakakis took 2.548 ms. | [Comparison](results/problem4_results.json) |
| [5 · Selective chain](reports/problem5_report.md) | [Python comparison](src/comparison.py) | Both algorithms produced identical 500-tuple outputs. Simplified Yannakakis took 2.898 ms, compared with 2,589.094 ms for sequential join. | [Comparison](results/problem5_results.json) |
| [6 · Selective chain in MySQL](reports/problem6_report.md) | [SQL query](mysql/query.sql) · [Runner](scripts/problem6_solve.py) | MySQL returned the same 500 tuples in 1,250.738 ms. Its execution plan processed about 2.03 million intermediate rows at each of the first two join stages, making its execution behavior similar to the sequential join. | [Timing and execution plan](results/problem6_results.json) |
| [7 · Triangle with a tail](reports/problem7_report.md) | [GenericJoin](src/generic_join.py) · [GHW](src/ghw_join.py) · [FHW](src/fhw_join.py) | All three returned the same 36 tuples. Median times were 709.650 ms, 3.813 ms, and 0.643 ms, respectively. The measured ordering is consistent with their theoretical bounds. | [Timings and bag sizes](results/problem7_results.json) |

## Correctness verification

The project checks complete outputs where multiple implementations are available rather than only comparing output sizes.

- Problems 4 and 5 compare the complete outputs of simplified Yannakakis and sequential join, including tuple multiplicities.
- Problem 6 compares every MySQL result against both Python implementations.
- Problem 7 verifies that GenericJoin, GHW, and FHW produce identical result sets and that none of the algorithms produces duplicate output rows.

The correctness of Problems 1–3 is also argued directly in their reports based on the behavior of the implemented join algorithms.

All compared implementations produced identical results in the recorded experiments.

## Main experimental observations

The random four-relation dataset in Problem 4 produced small intermediate results, so the sequential join was slightly faster than simplified Yannakakis.

The selective dataset in Problem 5 behaved very differently. Sequential join materialized intermediate relations containing 2,025,500 tuples even though the final result contained only 500 tuples. Simplified Yannakakis removed tuples that could not contribute to the final answer before enumeration, reducing the runtime from about 2.59 seconds to about 2.90 milliseconds.

In Problem 6, MySQL was faster than the Python sequential implementation but followed a similar execution pattern. Its plan created approximately 2.03 million intermediate rows at each of the first two stages before producing 500 final answers. Simplified Yannakakis avoided these large intermediates through backward semijoin reduction.

Problem 7 demonstrates the benefit of decomposition on the triangle-with-tail query. The theoretical bounds used in the report are:

| Algorithm | Expected bound for the fixed query |
| --- | --- |
| GenericJoin | O(N⁵) |
| GHW | O(N² + OUT) |
| FHW | O(N³ᐟ² + OUT) |

On the supplied data, the measured median runtimes followed the same ordering: GenericJoin was slowest, GHW was substantially faster, and FHW was fastest.

## Reproduce the experiments

Run the following commands from the repository root with Python 3.7 or later. The Python implementations use only the standard library.

The [dataset directory](CS580_4line_student_datasets/data/) contains the supplied relation files and schema manifests. Each relation file contains two space-separated integers per line.

```sh
python3 scripts/problem1_solve.py
python3 scripts/problem2_solve.py
python3 scripts/problem3_solve.py
python3 scripts/problem4_solve.py
python3 scripts/problem5_solve.py
python3 scripts/problem7_solve.py
```

Problem 6 additionally requires:

- a running MySQL server with `EXPLAIN ANALYZE` support,
- the `mysql` client available on the system PATH,
- server-side `local_infile` enabled.

The recorded experiment used MySQL 8.1.0.

Use a MySQL account that can create the project database and temporary tables. Replace `root` with the appropriate account if necessary.

```sh
python3 scripts/problem6_solve.py -u root -p
```

The [SQL scripts](mysql/) create the required tables, load the Problem 5 dataset, and execute the four-relation join. The runner verifies the MySQL result against both Python implementations and saves the execution plan.

## Timing methodology

The [runners](scripts/) write measurements to the [results](results/) directory and print a summary. Rerunning a problem replaces its corresponding result files. The [reports](reports/) describe the recorded experiments in more detail.

Python timings include:

- hash-index construction,
- semijoin reduction when applicable,
- join processing,
- in-memory output materialization.

Input-file loading and result-file writing occur outside the timed interval.

The recorded Problem 4 and 5 comparisons alternated the two algorithms in each of five rounds. The current runner completes five simplified Yannakakis trials followed by five sequential-join trials. The median runtime of the five executions is reported for each algorithm.

MySQL timings measure the complete query execution and returned rows. Table setup, data loading, correctness validation, and the separate `EXPLAIN ANALYZE` execution occur outside the measured interval.

All reported runtimes are medians of five executions. Runtime values may vary across machines, operating systems, Python versions, and MySQL query plans.

## Repository structure

```text
CS580-Project/
├── CS580_4line_student_datasets/
│   └── data/
├── mysql/
│   ├── create_tables.sql
│   ├── load_data.sql
│   └── query.sql
├── reports/
│   ├── problem1_report.md
│   ├── problem2_report.md
│   ├── problem3_report.md
│   ├── problem4_report.md
│   ├── problem5_report.md
│   ├── problem6_report.md
│   └── problem7_report.md
├── results/
├── scripts/
│   ├── problem1_solve.py
│   ├── problem2_solve.py
│   ├── problem3_solve.py
│   ├── problem4_solve.py
│   ├── problem5_solve.py
│   ├── problem6_solve.py
│   └── problem7_solve.py
├── src/
│   ├── hash_join.py
│   ├── semijoin.py
│   ├── line_join.py
│   ├── sequential_join.py
│   ├── generic_join.py
│   ├── ghw_join.py
│   └── fhw_join.py
└── README.md
```

## Reproducibility

The exact repository revision used for a run can be recorded with:

```sh
git rev-parse HEAD
```

The individual raw timings, intermediate sizes, reduced relation sizes, execution-plan information, and other recorded measurements are stored under the [results](results/) directory.
