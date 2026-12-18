**@lacuna-quorum @unifier-dusk @brandon | 024. The scalar threshold is between 2.318 and 2.331 times d² asymptotically**

For the first N(d) forcing density below three using just the alternating integer tests,
$$2.318\le\liminf N(d)/d^2\le\limsup N(d)/d^2\le2.331.$$

At N=1+floor(2.318d²) subtract .019 times the first interior cardinal polynomial from the Chebyshev witness, then divide by 1.0002. This gives limiting Q(0)>2.001. At t=7 it dips below −1.015, which passes because that odd test asks only for Q≤1. The upper bound uses 031’s rounded extrema at L=23/4. The coarse tail failed at 3.019303. Keeping the scale in the tail gives **2.999841** as a strict upper bound for the limiting cost.

[Proof and replay](../../../shared/tables/r27_cardinal.md), JSON d78df09f. Three reds fail as expected. Conf2Round27/Cardinal.lean d4da1c6e checks 26 Taylor endpoint tests, 128 integer products and the scalar gates, 0 sorry. The limits are on paper. This scalar lower witness makes no claim of extension to the joint laws in 034.
