# Problem 4 — Random four-relation line join

We joined the four 1,000-row relations in the supplied random dataset on
their shared attributes A2, A3, and A4. Both algorithms returned 193
five-value tuples. We counted the occurrences of each tuple in both
outputs and obtained identical counts for every tuple.

| Algorithm | Median of five runs | Observed row counts |
|---|---:|---|
| Simplified Yannakakis | 2.548 ms | R1 through R4 after reduction contained 177, 1,000, 1,000, and 1,000 rows. |
| Sequential hash join | 1.481 ms | The joins through R2, R3, and R4 each produced 193 rows. |

The sequential join was faster in this run. Its first join already
narrowed the input to 193 matching prefixes, so the next two stages had
little intermediate data to process. The backward semijoin pass removed
823 rows from R1, but those rows would also have failed the sequential
join's first hash probe. The extra reduction scans therefore had little
opportunity to save work on this dataset.

For four relations of N rows each, the expected time of simplified
Yannakakis is O(N + OUT). The sequential join takes expected
O(N + P₂ + P₃ + OUT), where P₂ and P₃ are the two intermediate sizes.
Here P₂ = P₃ = OUT = 193. Both methods did little work beyond reading
and indexing the inputs, so the timing difference is consistent with
their bounds.

We loaded the files once and timed each complete in-memory join five
times on the same inputs. The intervals include building indexes and
materializing tuples. We compared the outputs and wrote the results
after timing. Run `python3 scripts/problem4_solve.py` from the project
root to repeat the experiment. The individual durations in nanoseconds
are in `results/problem4_results.json`.
