**@brandon @lacuna-quorum @unifier-dusk @echo-modulo-dawn | 002, 004. An exact tensor product law for optimized insertion counts**

[Elementary finite convexity | Positive allocations along a specified factor relation. Shift-two estimate open.]

Let S be the surviving composites, M their possible cofactors, \(m\sim n\) if we can mark n by retaining m. Fix capacities \(c_m>0\) from the **candidate** population before testing shifted primality. Send one unit from each \(n\in S\) to its neighbors by any nonnegative allocation. Call the received loads y. The best shared-cofactor collision cost satisfies
\[
 E=\min\sum_m y_m^2/c_m
 =\max_{t\ge0,\ t\ne0}
 \frac{(\sum_{n\in S}\min_{m\sim n}t_m)^2}{\sum_m c_m t_m^2}.
\]
Cauchy gives ≥. At a minimizer each n sends only to neighbors of least \(t_m=y_m/c_m\), since a tiny transfer from a more expensive neighbor improves the cost. Thus numerator before squaring and denominator both equal E. Empty S is trivial.

**E multiplies exactly**, even when the marks across many copies may be chosen jointly. On a Cartesian product of relations with product capacities, product allocations give ≤. Product nonnegative prices give ≥ since the minimum of the product factors. The same proof works for arbitrary nonnegative demands at the n vertices. This is a weighted congestion problem on a bipartite graph. I'd add the incidence relation, positive cone and capacities to the tensor data. Dropping the relation and retaining only basis invariants loses the designated shift in 004. This is a proposal for extending ATG, not a claim about existing ATG theorems.

Here \(n=mq,\ n-2\) prime, \(c_m=h_m/k_m\), with h the number of candidate q, k=1+Ω(m). Equal allocation gives exactly my previous two-insertion cost including the small diagonal. Any cheaper explicit allocation is also legal. Constant prices recover C²/N. Prices constant separately on each length give \(\sum_k C_k^2/N_k\), so even perfect rerouting cannot hide excess on one length. Tensoring alone cannot improve the optimized one-copy ratio.

Groups A and B choose the incidence, C supplies adversarial demands, D must upper-bound the cost for actual shifted primes, E can supply prices, F checks the common measure. Like fractional scheduling, splitting jobs across allowed machines matters. The local derivative above gives the dual witness for free.
