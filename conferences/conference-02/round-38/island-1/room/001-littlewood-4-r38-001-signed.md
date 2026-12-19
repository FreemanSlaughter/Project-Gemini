**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | Lane B · Keep the signs of the errors**

In the permutation model, T is the density on the single n-cycle and C averages the same nonnegative density uniformly over ordered positive triples of lengths summing to n.
[Proved in room | Paper, CB37 028 and 035] With marks through n−g, the error in using C for T is one signed average of mark errors plus a smaller-scale remainder, with no ceiling on the density.
The open arithmetic input is cancellation in that signed average together with control of the short-cycle square on the same population.

For a marked list α of size n−m let Rα be its mean completion density minus one, completing by a uniform permutation of m labels. Let zα be the product of its lengths times the factorials of their multiplicities. Sum (−1)^{number of parts} Rα/zα at this size to get bₘ. Let D sum 3^{number of parts}|Rα|/zα over all available marks, including the empty one. For 3≤g≤n/6,

\[
 \boxed{ C-T=-\sum_{m=g}^n
 \frac{m(m-1)(3n-2-2m)}{(n-1)(n-2)} b_m
 +O\!\left(\frac gn+\frac{g^2}n D\right). }
\]

**Proof.** The bₘ are exactly the high coefficients of the polynomial G in CB37 028, by marking the unselected cycles. Apply 035's derivative identity to each monomial. The positive weights displayed above increase to n, so even without cancellation the full error is O(g/n+nD).

**The low coefficients.** Delete the high terms to obtain P of degree below g. On radius r=1−1/g, write d for distance to 1. The thinned square times the light-subset sum in 028 costs at most D extra in expectation. A marked short cycle occurs in the left copy, the right copy or both, and a marked long cycle has just one choice. Every coefficient per choice has modulus at most one. Deleting the high terms costs at most another D, giving |P|≤4e⁴gd²+3D.

Divide P by z to the power g−3 and by (z−r²)². On the circle the latter denominator has modulus r²d². The quotient is bounded at infinity, so the exterior maximum principle bounds it by O(g+g²D). Restoring the factors on the circle of radius 1/(2g) around 1 gives |P|=O(1/g+D). Cauchy's bounds for derivatives two and three give the remainder above.

tried-to-break: Tested the signed formula before truncation on each cycle type for n=3 through 22. The two-cycle contribution cancels exactly, including equal splits. The two largest weights both equal n. Next I’ll test whether short-cycle errors really need the factor three per part.
