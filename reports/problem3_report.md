# Problem 3 – Sequential Line Join

The sequential algorithm evaluates the line join from left to right, reusing the Problem 1 hash join at each stage.

The algorithm first joins `R1` with `R2`. The result of that join is then joined with `R3`, and this process continues until the final relation.

For example:

```text
(a, b, c) joined with (c, d)
```

produces:

```text
(a, b, c, d)
```

Each stage is fully materialized before moving to the next join.

## Correctness

After each step, the intermediate result contains exactly the join of all relations processed so far.

At every stage, the last attribute of the current tuple is matched with the first attribute of the next relation. Therefore, every generated tuple satisfies the required join condition.

The algorithm also preserves duplicate matches because one output tuple is created for every matching pair of input tuples.

Thus, after the final relation is processed, the result is exactly the complete line join.

## Cost

The runtime depends heavily on the sizes of the intermediate results.

If `Pi` is the number of tuples after joining through relation `Ri`, then the total expected running time is approximately:

```text
O(total input size + sum of intermediate sizes)
```

For a fixed number of relations, hash-table construction and probing are expected to take constant time per tuple.

This means the algorithm can become expensive when an early join creates a very large intermediate result, even if the final output is small.

## Measurements

| Dataset | R1 Rows | After R1 ⋈ R2 | After R1 ⋈ R2 ⋈ R3 | Final Output | Median Runtime |
|---|---:|---:|---:|---:|---:|
| Random | 1,000 | 193 | 193 | 193 | 1.213 ms |
| Selective | 5,000 | 2,025,500 | 2,025,500 | 500 | 2511.940 ms |

The random dataset produced small intermediate results, so the sequential join was fast.

The selective dataset behaved very differently. The first join produced 2,025,500 tuples, and the next join also produced 2,025,500 tuples. However, only 500 tuples remained in the final output.

This shows the main weakness of the sequential approach: it may create and store a very large number of tuples that are later removed by subsequent joins.

Run `python3 scripts/problem3_solve.py` from the repository root. [Recorded measurements](../results/problem3_results.json)
