## Problem 6 - MySQL Comparison

For Problem 6, I ran the same selective 4-relation join from Problem 5 in MySQL. Each relation contained 5,000 tuples.

The MySQL query returned the same 500 tuples as both Python implementations.

| Implementation | Median Runtime |
|---|---:|
| Simplified Yannakakis | 2.898 ms |
| Sequential Join | 2589.094 ms |
| MySQL | 1250.738 ms |

MySQL was much slower than the simplified Yannakakis implementation, but faster than the sequential Python join.

The `EXPLAIN ANALYZE` output showed that MySQL used hash joins in the order:

```text
R1 ⋈ R2
then ⋈ R3
then ⋈ R4
```

After the first join, the intermediate result contained about 2.03 million rows. A similarly large intermediate was processed before the final join reduced the result to 500 tuples.

This behavior is similar to the sequential join from Problem 3, which also creates a very large intermediate result before later joins remove most of the tuples.

The simplified Yannakakis implementation is much faster because it performs semijoin reduction first and removes tuples that cannot contribute to the final result before full join enumeration.

Although MySQL follows a strategy similar to the sequential join, its database execution engine processes the large intermediate joins more efficiently than the Python implementation.

All three methods produced the same final result, so the difference is mainly in how much intermediate data each method processes.

### Reproducing the Experiment

Run the Python script from the repository root:

```bash
python3 scripts/problem6_solve.py -u root -p
```

The raw timings and MySQL execution plan are saved in:

```text
results/problem6_results.json
```