# Problem 7 — Triangle with a seven-edge tail

R1(A1,A2), R2(A2,A3), and R3(A1,A3) form a triangle. R4(A3,A4) through R10(A9,A10) form a path attached at A3. An answer assigns all ten attributes and satisfies all ten relations. The supplied schema specifies set semantics. Let N be the largest input relation size and OUT the number of distinct answers. The bounds below assume a fixed query and expected constant-time hash lookups.

## GenericJoin

Bind attributes in order A1 through A10. For an edge Ri, let Iᵢ[x] be the set of second-column values indexed under first-column value x, and Kᵢ its set of keys. Build each index once. An intersection enforces all edges that constrain the next value. Checking the next edge's key set rules out an immediate dead end.

```text
for a1 in K1 ∩ K3:
    for a2 in I1[a1] ∩ K2:
        for a3 in I2[a2] ∩ I3[a1]:
            if a3 in K4:
                extend((a1, a2, a3), 4)

extend(prefix, i):
    if i = 10:
        emit prefix followed by each value in I10[last(prefix)]
    else:
        for v in Ii[last(prefix)] ∩ K(i+1):
            extend(prefix followed by v, i+1)
```

Each answer follows one branch because every edge permits its assigned values. Every emitted tuple has passed all ten edge tests.

For indexed GenericJoin, intersections that scan the smaller set give the fractional edge-cover bound for the fixed query. The full query has cover weight 5. R1, R4, R6, R8, and R10 cover all ten attributes, and each unit of edge weight covers at most two attributes.

The expected worst-case time is therefore O(N⁵). The exponent is attainable when each attribute has d values and each edge contains all d² pairs, yielding d¹⁰ answers.

[Ngo, Ré and Rudra, *Skew Strikes Back*](https://sigmod.org/publications/sigmodRecord2/1312/03.principles.ngo.pdf)

## Generalized hypertree decomposition (GHW)

Use a root bag {A1,A2,A3}, followed by the seven binary tail bags in path order. Each edge belongs to a bag, and the bags containing each attribute form a connected subtree. R1 and R2 together cover the root bag, giving integral width 2. Each tail bag needs only its own relation.

```text
pairs = hash join R1 and R2 on A2
triangle = triples (a1,a2,a3) in pairs for which (a1,a3) belongs to R3
return join_bags(triangle, R4 through R10)

join_bags(triangle, tail):
    for i from 9 down to 4:
        keep rows of Ri whose second value occurs first in the surviving R(i+1)
    keep triangle rows whose A3 occurs first in the surviving R4
    index each surviving tail relation by its first value
    extend each surviving triangle along the indexed tail and emit every completion
```

Joining R1 with R2 can materialize N² triples before the R3 membership test. The backward pass keeps exactly the rows that can reach the end of the tail. Each prefix visited during enumeration has at least one completion, so enumeration costs O(OUT) at fixed depth.

The total expected time is O(N² + OUT).

## Fractional hypertree decomposition (FHW)

Use the same bags. In the triangle bag, give R1, R2, and R3 weight ½ each. Each attribute touches two of these edges, so its coverage is 1. Covering three attributes with binary edges requires total weight at least 3/2. This gives the root bag fractional width 3/2. Each tail bag has width 1.

```text
triangle = empty set
for a1 in K1 ∩ K3:
    for a2 in I1[a1] ∩ K2:
        for a3 in I2[a2] ∩ I3[a1]:
            add (a1,a2,a3) to triangle

return join_bags(triangle, R4 through R10)
```

The intersection enumerates exactly the triangles in expected O(N³ᐟ²) time under the triangle's fractional cover. The common bag reduction and enumeration then cost O(N + |triangle| + OUT).

The total expected time is O(N³ᐟ² + OUT).

## Measurements on the supplied data

Each of the ten files contains 500 rows. The runner measured five complete in-memory calls per algorithm. The times include index construction and output materialization.

All three algorithms produced the same 36 distinct ten-column tuples. The runner also verified that none of the algorithms produced duplicate output rows and that all three result sets were identical.

| Algorithm | Theoretical bound | Median | Observed work |
| --- | --- | ---: | --- |
| GenericJoin | O(N⁵) | 709.650 ms | Enumerated 548 triangle assignments and produced 36 final tuples. |
| GHW | O(N² + OUT) | 3.813 ms | Built 40,748 R1–R2 triples, of which 548 passed the triangle test. |
| FHW | O(N³ᐟ² + OUT) | 0.643 ms | Enumerated the 548 triangles directly by intersection. |

The measured ordering is consistent with the theoretical bounds on this dataset. GenericJoin performed the most work, GHW avoided much of that work through decomposition, and FHW avoided the large two-edge triangle intermediate by directly enumerating the triangle using intersections.

Both decomposition-based methods reduced the triangle bag from 548 rows to 36 before final enumeration. R4 through R9 each retained 36 rows after backward reduction, while the terminal R10 kept its 500 input rows.

GHW first materialized 40,748 R1–R2 triples and then tested the closing R3 edge. FHW avoided this intermediate and directly enumerated the 548 valid triangles. This explains why FHW was faster than GHW on the supplied data.

A single input size cannot establish an empirical growth exponent, but the observed runtimes are consistent with the relative theoretical costs of the three approaches.

Run `python3 scripts/problem7_solve.py` from the repository root. The five individual timings and bag sizes are in [the recorded results](../results/problem7_results.json).