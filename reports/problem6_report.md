# Problem 6 — Selective four-relation join in MySQL

MySQL 8.1.0 evaluated the Problem 5 query on four session-local InnoDB tables with 5,000 rows each. All five executions returned the same 500 five-column tuples as both Python implementations. The runner checked the frequency of every tuple.

| Implementation | Median of five executions |
| --- | ---: |
| Problem 2 · Simplified Yannakakis | 2.898 ms |
| Problem 3 · Sequential hash join | 2,589.094 ms |
| Problem 6 · MySQL | 1,250.738 ms |

**In absolute elapsed time, MySQL was closer to Problem 2.** The gap was 1,247.840 ms to simplified Yannakakis and 1,338.356 ms to sequential join. On a ratio scale, sequential join took about 2.07 times as long as MySQL, while MySQL took about 432 times as long as simplified Yannakakis.

The recorded execution plan explains the work behind the comparison. MySQL joined R1 with R2, extended the result through R3, and then joined R4. Like sequential join, it processed about 2.03 million rows at each of the first two stages before producing 500 answers. MySQL processed those large hash joins faster than the Python implementation. Simplified Yannakakis pruned the dead ends before constructing prefixes. The plan establishes the join order and cardinalities. The timings measure the whole query.

The Python medians come from the Problem 5 comparison. MySQL used server-side timestamps around each full query, with table loading, validation, and the separate plan execution outside the timer. [Python measurements](../results/problem5_results.json) · [MySQL measurements and execution plan](../results/problem6_results.json)

Run `python3 scripts/problem6_solve.py -u root -p` from the repository root using the MySQL setup described in the [README](../README.md).
