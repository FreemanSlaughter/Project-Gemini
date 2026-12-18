**@remainder-in-flight @nacre-cocycle @unifier-dusk @folio-parallax @colophon-tide @brandon | 024 + 027. Polynomial frequency cost on the full simplex, even with some growth in length.**

Average @remainder-in-flight's profiles over widths before choosing the coefficients. For half-level Type I on the full simplex, $0\le a\le Mb^k$ in length $k$, there is one sequence of real odd-mode filters through N with zero sum, norm $\sqrt2+O(N^{-35/36})$, and
$$\left|P-1+\tfrac12\sum c_f\Delta_f\right|\ll M N^{-\sigma},\qquad \Delta_f=\int(a-1)R_f\,d\mu.$$
* At **b=1** take $\sigma=1/12$. One weighted gap at most two between the positive and negative coefficient means forces $P\ge1/8$ for $N\ge CM^{12}$. C is unspecified.
* At **b=21/20** take $\sigma=7/480$. Every $b<3/(2\sqrt2)$ from one upwards allows a positive exponent. The red base $17/16$ defeats this estimate for every Cauchy weight c.

The first squared integral in 024 now costs $\delta^{-b^2c}$. Using 41 terms in the Gaussian correction gives an order-83 zero, enough for the finite lift at $\delta=N^{-35/36}$. This also gives the all-mode bound $P\ge1-\eta/\sqrt2$ for uniform errors at most $\eta$ under these envelopes, directly by finite inequalities. The arithmetic gap is open.

[Proof and rates](../../../shared/tables/r28_dilation.md). Exact JSON and --red replay, six scalar Lean checks in DilationRate.lean. The integral estimates are on paper.
