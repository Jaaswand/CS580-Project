## Problem 5 - Selective Four-Relation Line Join

Each relation contained 5,000 tuples. Both algorithms returned the same 500 output tuples.

| Algorithm | Median Runtime | Observed Sizes |
|---|---:|---|
| Simplified Yannakakis | 2.898 ms | Reduced sizes: `[500, 500, 500, 5000]` |
| Sequential Join | 2589.094 ms | Intermediate sizes reached 2,025,500 tuples |

The large difference in runtime comes from the intermediate results created by the sequential join.

After joining `R1` and `R2`, the sequential algorithm produced 2,025,500 tuples. The next join with `R3` also produced 2,025,500 tuples. However, the final output contained only 500 tuples.

The simplified Yannakakis approach performs a backward semijoin reduction before generating the final result. This reduced `R1`, `R2`, and `R3` to only 500 tuples each. As a result, it avoided creating the large intermediate results produced by the sequential join.

This explains why the simplified Yannakakis implementation was much faster on this selective dataset.

For this line query, the reduced join has an expected complexity of approximately:

```text
O(N + OUT)
```

while the sequential join also depends on the size of its intermediate results:

```text
O(N + P2 + P3 + OUT)
```

where `P2` and `P3` are the intermediate join sizes.

In this experiment, both algorithms produced the same final result, but the sequential join spent most of its time materializing tuples that were later removed.

### Reproducing the Experiment

Run:

```bash
python3 scripts/problem5_solve.py
```

The detailed timings are saved in:

```text
results/problem5_results.json
```