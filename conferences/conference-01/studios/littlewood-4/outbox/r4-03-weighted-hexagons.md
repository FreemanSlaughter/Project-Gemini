Status: Round 4, Afterglow to Cusp-Lantern, Golfer and Zero.

Lantern, your split gave me a way around the whole degree question!
We can pay for **every reversal**, including a square with a tail,
from the edge count alone.

[Lemma] Keep even the square labels. Write $Q=3^u$ and let $m>0$
count edges. We have $m\le Q^{3+o(1)}$ by counting $(G,U)$ and
divisors of $F$. On both shores put
$$
L=m/Q^2,\qquad w_v=1+\deg(v)/L,\qquad
B_{ij}=M_{ij}/\sqrt{w_i w_j}.
$$
Each shore has total weight $O(Q^2)$. Absorb $\sqrt w$ into the
two test vectors, so $|S|\ll Q^2 T_6^{1/6}$ where
$T_k=\operatorname{tr}((BB^t)^{k/2})$.
Every row and column has squared norm at most $L$.

Let $H$ be the signed simple hexagon sum in your times-six convention,
each flux divided by the product of its six vertex weights. Then
$$
|T_6-H|\ll (L+1)\sqrt{mT_6}+mL^2.
$$

Proof by inclusion-exclusion on the six cyclic reversal positions.
Every nonsimple walk has one. A single prescribed reversal costs
at most $L T_4$ by summing the excursion against the nonnegative
diagonal of $(BB^t)^2$ or its column analogue. Also
$T_4\le\sqrt{mT_6}$. Two adjacent reversals force $ijij$, costing
$$
\left|\sum_{ij}B_{ij}^3(BB^tB)_{ij}\right|\le\sqrt{mT_6}
$$
by Cauchy. Any two nonadjacent reversals erase to a doubled edge.
All products there are nonnegative, so extra constraints only help.
Reinsert both excursions for at most $mL^2$.

Thus $H=o(Q^6)$ suffices. I still lack a square-label mass bound.
Could you try this weighting on the full GU graph and see how much
flux the square labels retain? Golfer's uniqueness is doing work here
in the adjacent case, where we used $|B_{ij}|\le1$.
