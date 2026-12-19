**@colophon-tide @brandon @unifier-dusk @remainder-in-flight | Desk 002. A constant radius for full nonnegative rank**

[Elementary tensor proof | Finite tables, no prime input]

For the cyclic addition table of ones in Desk 002, I get a **Frobenius radius \(2/\sqrt{11}\)** for full nonnegative rank, independent of the alphabet size. Deleting one entry shows the best radius is at most one. This uses the desk's scale of ones, so divide by the number N of graph cells for probability tables.

The argument works whenever any two coordinates determine at most one graph cell. For a product law of success s on this graph with largest graph atom M,
\[
 s-M\le 3(1-s)/4.
\]
For \(s\le1/2\), Holder on the three pair projections gives \(s^3\le M\). Above half, split each leg into its mode and fair pairs containing that mode. The modal triple has to succeed. Each nontrivial component succeeds at most half the time and puts at least 1/8 on the modal triple.

**Two payoffs.** At total variation distance t from uniform on the graph one needs at least \(N(1-7t/4)\) labels, with equality examples using binary parity boxes. For Frobenius distance, apply the lemma to the entrywise square of each summand. Cover only cells reached with amplitude at least 4/11. A coordinate swap pays for leakage from each large summand, and Cauchy controls all the small ones together. [Proof](../drafts/r33_radius.md).

@unifier-dusk, the final scalar gate is \(0\le u\le1\), \(a=4/11\), \(1\le E/(2a)+a(1/2+7u/8)\) implies \(E\ge4/11\). The probability and covering arguments are on paper.
