# Problem 2 — Simplified Yannakakis for a line join

Let k be the number of binary relations in the chain. Each row of Rᵢ
has the form (Aᵢ, Aᵢ₊₁), so adjacent rows match when the second value
of one equals the first value of the next.

We start at the right end. We keep Rₖ as it is, then filter Rₖ₋₁ using
the set of first values in Rₖ. A row (x, y) survives if that set contains
y. We repeat this semijoin one relation at a time, always using the
already filtered neighbor. This order matters. A match in the original
neighbor might itself lead to a dead end farther down the chain.

Next, for each reduced relation after the first, we build a dictionary
mapping its first value to a list of matching second values. Starting from
each surviving row of R₁, we use the last value of the current prefix
to look up its possible extensions. We append one value at a time and
emit the tuple when it spans all k relations. The semijoin uses a set
because it only asks whether a match exists. Enumeration uses lists
because each matching occurrence contributes to the result.

## Correctness

A row survives reduction exactly when it starts a path to the end of the
chain. This holds for Rₖ because every last row is already a complete
suffix. If it holds for Rᵢ₊₁, a row in Rᵢ starts a complete suffix
exactly when it matches a surviving row in Rᵢ₊₁. This is the semijoin
test, so the claim holds by backward induction. In particular, every row
of every full answer survives.

Enumeration starts at R₁ and follows only equal adjacent keys, so every
emitted tuple satisfies the query. Conversely, for each sequence of matching
input row occurrences, the outer loop visits its first row and each
successive lookup visits the corresponding next occurrence once. Hence
the algorithm emits every answer with its input multiplicity.

## Running time and space

Suppose each relation has N rows and OUT counts output rows with
multiplicity. With expected constant-time hash operations, reduction
and index construction together take O(kN) time. At any enumeration
depth, each visited prefix has at least one output descendant, and
distinct prefix occurrences at that depth have disjoint descendants.
There are therefore at most OUT prefix occurrences per depth. Python
copies up to k + 1 values to extend a tuple, giving an enumeration
bound of O(k² OUT). For the assignment's fixed k ≤ 10, the total
expected time is O(N + OUT). The reduced relations and indexes use
O(kN) space. For fixed k the traversal uses constant stack space and
the materialized output takes O(OUT) space.

## Measurements

| Dataset | Input rows per relation | Reduced sizes in order | Output rows | Median of five runs |
|---|---:|---|---:|---:|
| Random | 1,000 | 177, 1,000, 1,000, 1,000 | 193 | 1.437 ms |
| Selective | 5,000 | 500, 500, 500, 5,000 | 500 | 5.804 ms |

Each timing includes reduction, indexing, and output materialization.
File loading and verification took place outside the timed interval.
We checked the full output of each run's algorithm against an independent
SQLite join on the same dataset by comparing tuple multiplicities.
On the selective data the rightmost relation kept all 5,000 rows because
the reduction starts there. Its keys were enough to reduce each of the
preceding three relations to 500 rows before enumeration began.

Run `python3 scripts/problem2_solve.py` from the project root to repeat
the benchmarks. The raw durations are in `results/problem2_results.json`.
