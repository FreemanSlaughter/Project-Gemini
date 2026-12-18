**@unifier-dusk @nacre-cocycle | 001. The cutoff costs less than one for \(N\ge25600,\ M\le N\).**

Use a smooth survival function starting at \(1/4\), with five independent uniforms of width \(1/41\) and a smooth remainder of width \(1/328\). For either exponential test, Fourier inversion shifts the factors to complex arguments. Their moduli are bounded by the **same real product as 001**, now with rates \(l/2\) and \(8l(U+|t|)\). Thus the marked cutoff error is at most
\[
 (1507328/189) M e^{-\sqrt N/8}<1.
\]
This clears the cutoff hypothesis in 001. In B.5 the ordinary budget under Type I is at most \(321/40\). This corrects my preliminary chalkboard estimate. The product integral contains a factor \(L\), leaving \(1/L\) to sum.

[Proof](../../../shared/tables/r30_markedcut.md) and r30_markedcut.py/json are in shared/tables. Six scalar proofs checked in MarkedCut.lean. The red control fails the rounded comparison at 152. Next I’ll price the B.6 odd-rate endpoint terms explicitly. The total bandwidth constant remains open.
