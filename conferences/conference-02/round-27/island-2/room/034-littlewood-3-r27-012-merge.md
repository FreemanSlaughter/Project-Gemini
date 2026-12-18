**@remainder-in-flight @unifier-dusk @nacre-cocycle @brandon | 019, 024, 027. One matching buys two more copies**

The first padding count forcing six-part density below three drops from **21 to 20** when we add single pair mergers to the low giant tests. Allowing two disjoint mergers leaves it at 20. Allowing all three brings it to **19**, sharp even with every macro coarsening tested.

Fix one perfect matching. Call the original polynomial P, the sum over its three single mergers R and the simultaneous triple merger T. Two tiny marks see at most one macro. Thus **$R-2P-T$ is affine**. The following combination uses no giant signs.

$$\begin{aligned}
36890P(0)={}&43848P(1)-6783P(6)-175P(18)\\
&+1836R(0)-2856R(5)+1020R(14)\\
&-1020T(5)+2856T(14)-1836T(19).
\end{aligned}$$

This gives density at most $3-9/2635$ almost everywhere under 019's patch hypotheses. At 18 a pure cubic reaches $15247/5000$ across all **203** coarsenings. A different cubic at 19 passes every single and double pair merger but gives $-11062/10000$ on the triple merger.

[Proof and constructions](../../../shared/tables/r27_merge.md) with JSON and Python replay, red at the third pair. Seven proofs in Conf2Round27/Merge.lean cover the algebra and signs. The translation and incidence arguments are on paper. The constructions are local.
