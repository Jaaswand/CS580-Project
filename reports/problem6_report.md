# Problem 6 — Selective four-relation join in MySQL

MySQL 8.1.0 evaluated the Problem 5 query on four session-local InnoDB tables with 5,000 rows each. All five executions returned the same 500 five-column tuples as both Python implementations. The runner checked the frequency of every tuple.

| Implementation | Median of five executions |
| --- | ---: |
| Problem 2 · Simplified Yannakakis | 2.898 ms |
| Problem 3 · Sequential hash join | 2,589.094 ms |
| Problem 6 · MySQL | 1,250.738 ms |

MySQL's runtime fell between the two Python implementations. Numerically, its elapsed time was slightly closer to simplified Yannakakis than to the sequential join. However, its execution strategy was much closer to the sequential join.

The recorded execution plan shows that MySQL first joined R1 with R2, then extended that result through R3, and finally joined R4. It processed about 2.03 million rows at each of the first two intermediate stages before producing only 500 final answers. This is the same intermediate-result behavior seen in the sequential join from Problem 3.

The difference is that MySQL processed these large intermediate joins much faster than our Python sequential implementation. Simplified Yannakakis behaved differently: it first performed backward semijoin reduction and removed tuples that could not contribute to the final result. As a result, it avoided constructing the large 2.03-million-row intermediates entirely.

Therefore, although MySQL's measured runtime happened to be numerically closer to simplified Yannakakis, its query-processing behavior was much closer to the sequential join.

The Python medians come from the Problem 5 comparison. MySQL used server-side timestamps around each full query, with table loading, validation, and the separate execution-plan run outside the timer. [Python measurements](../results/problem5_results.json) · [MySQL measurements and execution plan](../results/problem6_results.json)

Run `python3 scripts/problem6_solve.py -u root -p` from the repository root using the MySQL setup described in the [README](../README.md).