# Problem 5 - Selective Four-Relation Line Join

Each relation contained 5,000 tuples. Both algorithms returned 500 output tuples. We compared the complete outputs, including tuple multiplicities, and confirmed that the two algorithms produced identical results.

| Algorithm | Median Runtime | Observed Sizes |
|---|---:|---|
| Simplified Yannakakis | 2.898 ms | Reduced sizes: `[500, 500, 500, 5000]` |
| Sequential Join | 2589.094 ms | Intermediate sizes reached 2,025,500 tuples |

Each A2 key from 1 through 10 occurs 450 times in R1 and 450 times in R2. Those ten keys contribute 10 × 450 × 450 = 2,025,000 pairs to the first join. The other keys contribute 500 more. The sequential algorithm materializes 2,025,500 triples after R2 and 2,025,500 quadruples after R3. No tuple with one of the ten frequent keys survives the join with R4.

Simplified Yannakakis starts at R4 and filters backward. Only 500 rows survive in each of R1, R2, and R3, so enumeration skips all 2,025,000 pairs from the frequent keys.

This explains the large runtime difference. The sequential join spends most of its time creating and processing intermediate tuples that are eventually discarded. Simplified Yannakakis removes those dead ends before enumeration, so it avoids constructing the large intermediate results.

For this fixed chain, the expected runtime is O(N + OUT) for the reduced join and O(N + P₂ + P₃ + OUT) for the sequential join, where P₂ and P₃ count the two materialized intermediates.

Run `python3 scripts/problem5_solve.py` from the repository root. [Recorded measurements](../results/problem5_results.json)