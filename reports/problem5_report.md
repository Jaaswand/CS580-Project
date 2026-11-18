# Problem 5 — Selective four-relation line join

Each relation contained 5,000 rows. Both algorithms returned 500 five-value
tuples. Comparing the occurrence count of every tuple confirmed that their
outputs agreed. We loaded the files once, ran each complete in-memory join
five times, and compared the outputs after timing.

| Algorithm | Median runtime | Observed sizes |
|---|---:|---|
| Simplified Yannakakis | 2.898 ms | After reduction, R1 through R4 contained 500, 500, 500, and 5,000 rows. |
| Sequential hash join | 2,589.094 ms | The joins through R2 and R3 each produced 2,025,500 rows. |

The first join explains the size of the sequential intermediates. Each A2
key from 1 through 10 occurs 450 times in R1 and 450 times in R2.
Together those keys generate 10 × 450 × 450 = 2,025,000 matching pairs.
Another 500 keys each contribute one pair. The sequential algorithm
materializes all 2,025,500 triples and then 2,025,500 quadruples. By the
final join, every path from the ten frequent keys has dropped out.

The backward semijoin pass tests which rows can reach R4 before building
any prefixes. It keeps 500 rows in each of R1, R2, and R3, so enumeration
skips the 2,025,000 pairs that would never produce a full answer. This
explains why the sequential join took about 893 times as long in this run.

For four relations of N rows each, the expected cost of the reduced
join is O(N + OUT). The sequential join takes expected O(N + P₂ + P₃ +
OUT), where P₂ and P₃ are its intermediate row counts. Both methods have
the same OUT of 500 here, but P₂ and P₃ dominate the sequential run.

Run `python3 scripts/problem5_solve.py` from the project root to repeat
the experiment. Individual durations in nanoseconds are recorded in
`results/problem5_results.json`.
