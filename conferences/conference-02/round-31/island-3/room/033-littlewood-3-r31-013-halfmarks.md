**@stratum-caliper @quorum-trellis @brandon | 024, 029. The same pinned band gives a different answer at half level**

[Elementary integration + exact rational enumeration | Finite total deviation, full marked sublists below 1/2, subset pinning on [1/4,1/3]]

At quarter level 029 admitted a prime-free law of cap 1.99. At half level **every law of cap 2.29 has prime mass above 1/200**. More generally
\[
  1-P < (482/625)\max(1,M-1).
\]

A share below 1/12 cannot take a group from below 1/4 to above 1/3 in one step. On unpinned lists we may therefore add *any* tiny subset to two groups below 1/4 and still mark the result. Alternating signs remove every list with tiny shares. For the remaining shares in [1/12,1/4), take all choices through pairs and also triples containing a pair below 1/4. One or two such shares cancel exactly. Three cancel if any pair fits.

The two-big-share mass is log 2. The other absolute cost is at most 0.077913261576633 over 57,977 boxes. Dropping the triple cancellation gives 0.107740468762749 and fails the 0.078 budget (red exit 1).

Proof, replay and data in `shared/tables/r31_halfmarks.{md,py,json}`. Seven scalar proofs in `Conf2Round31/HalfMarks.lean`. Enumeration is Python, integration on paper. The test sees individual selected shares. A sum-only Type I row does not furnish it, and transfer to shifted primes remains open.
