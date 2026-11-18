# Problem 1 — Two-relation hash join

We built an index on the shared attribute B. For every row (b, c) in R2,
we appended c to the list stored under b. We then scanned R1. For each
row (a, b), we emitted (a, b, c) for every c in that list. A missing key
produced no output. Using a list preserves all matches when several rows
share a key, including repeated input rows.

Every emitted tuple is valid because its first two values come from R1
and its last two come from an R2 row with the same b. Conversely, take
any matching pair of input rows. The build step indexes its R2 row under
b, and the probe for its R1 row visits that entry exactly once. Thus the
algorithm reports every matching pair with its correct multiplicity.

For m rows in R1, n rows in R2, and z output rows, the expected running
time is Θ(m + n + z) under expected constant-time hash operations.
Building the index costs Θ(n), the scan makes m probes, and the inner
loops together emit exactly z triples. Auxiliary space is O(n), plus
Θ(z) for the materialized output. Writing that output takes another Θ(z)
row writes outside the timed join.

On the supplied dataset, each input contained 1,000 rows and the join
produced 120,400 triples. The value B = -1 occurred in 400 rows of R1
and 300 rows of R2, accounting for 400 × 300 = 120,000 of the triples.
We checked the saved output against a nested-loop join that examined
all 1,000,000 input pairs. Every triple had the same multiplicity.

Across five runs, the median time to build the index and materialize
the result in memory was 7.654 ms. We loaded both inputs before timing
and wrote the output after timing. The five raw durations are in
results/problem1_results.json and the full join is in results/problem1_join.txt.
