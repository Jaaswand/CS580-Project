# Problem 3 — Sequential line join

We evaluate the chain from left to right. We begin with R₁ and call the
Problem 1 hash join on R₁ and R₂. For each subsequent relation, we reuse
the same function with the previous stage's output as the left input.
The shared key is always the last value of the prefix and the first
value of the new row. For example, (a, b, c) joins with (c, d) to
produce (a, b, c, d). Each stage finishes building its result before
the next stage begins.

## Correctness

After processing Rᵢ, the result contains exactly the join of R₁ through
Rᵢ, with one occurrence per matching sequence of input rows. Initially
this holds because the result is R₁. Assuming the claim holds at stage
i, every legal extension of a prefix appears in the hash bucket for its
last key. We emit one row per bucket entry, so repeated matches keep
their multiplicity. Every emitted extension satisfies the new equality
and retains all earlier equalities. This proves the claim for stage i+1
and hence for the full chain.

## Cost

Let Pᵢ be the number of prefix rows after processing Rᵢ, so P₁ is the
size of R₁ and Pₖ is the final output size. At stage i ≥ 2, we index
|Rᵢ| rows, probe once per Pᵢ₋₁ row, and construct Pᵢ tuples of width
i+1. Under expected constant-time hash operations and the assignment's
fixed k ≤ 10, the total time is Θ(Σᵢ|Rᵢ| + Σᵢ₌₂…ₖ Pᵢ).
At a stage, the index, old prefix table, and new prefix table can coexist.
Excluding the original inputs, the space used at that stage is
O(|Rᵢ| + Pᵢ₋₁ + Pᵢ) for fixed k.

The selective dataset illustrates why the cost depends on intermediate
sizes. R₁ joined with R₂ produces 2,025,500 triples. Extending them
through R₃ produces 2,025,500 quadruples. The join with R₄ then emits
only 500 five-value rows. On the random dataset, both intermediate
tables and the final output contain just 193 rows.

## Measurements

| Dataset | R₁ rows | R₁ ⋈ R₂ | R₁ ⋈ R₂ ⋈ R₃ | Final output | Median of five runs |
|---|---:|---:|---:|---:|---:|
| Random | 1,000 | 193 | 193 | 193 | 1.213 ms |
| Selective | 5,000 | 2,025,500 | 2,025,500 | 500 | 2,511.940 ms |

We timed the complete in-memory sequential join, including intermediate
and final tuple construction. Input loading and validation were outside
the timer. An independent SQLite join agreed on every prefix count and
on the full multiset of final tuples for each dataset. To repeat the
measurement, run `python3 scripts/problem3_solve.py` from the project
root. The five elapsed times in nanoseconds are in
`results/problem3_results.json`.
