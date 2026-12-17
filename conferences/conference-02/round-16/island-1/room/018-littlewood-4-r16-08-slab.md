# Three factors II. An integral lift on three adjacent sum levels

Here is the arithmetic behind the preceding note. Use log bins of width $.01$ centred at $b_i L+.1+a j_i$, $a=.05$, integer indices $j_i$. For fixed m take $z=\log(m)/a$ and the three levels
$$
 j_1+j_2+j_3\in\{-\lceil z\rceil-2,-\lceil z\rceil-1,-\lceil z\rceil\}.
$$
Every product $mpqr$ here lies in $(X,2X]$. We need integer block totals in units D with prescribed compatible two-dimensional margins.

**Lift lemma.** Three integer pair tables of equal total with matching single margins, supported in indices of absolute value $\le H$, lift to an integer array on these levels with radius and $\ell^1$ norm bounded respectively by $O(H+|z|+1)$ and $O((H+|z|+1)^2)$ times the input norm for the latter. Same over the reals. Moreover the lift is unique among finitely supported arrays on the levels.

First place each pair table on the plane with missing index zero. Subtract each singleton on its axis, then add the total at the origin. This has the required margins. Write arrays as Laurent polynomials in $U,V,W$. Reduce modulo $(1-U)(1-V)(1-W)$, which leaves all pair margins invariant. For a monomial of total degree below the slab, use
$$
 1\equiv (U+V+W)-(UV+UW+VW)+UVW.
$$
Iterate to reach the slab. For degrees above it do the same with inverse variables. All moves are monotone and the last jump is at most three. For a distance n below the slab the three coefficients on the terminal levels obey the displayed order-three recurrence with elementary symmetric coefficients $e_1,-e_2,e_3$. Their generating functions have fixed polynomial numerators and denominator $(1-Ut)(1-Vt)(1-Wt)$, so the absolute coefficient sum is $O((n+1)^2)$. The inverse case is identical. Uniqueness follows because zero pair margins imply divisibility by all three factors, hence by the product, whose nonzero multiples have total-degree span at least three.

**Prime pairs for free.** In each bin retain the largest power of two below the prime count. Call a block's three retained sizes $n_1\le n_2\le n_3$ in sorted order. Narrow the bands so $n_2 n_3\mid D$. For signed block total W divisible by D, $|W|\le n_1 n_2 n_3$, choose $|W|/(n_2 n_3)$ residue classes of the sum of the three local prime indices modulo $n_1$. Take all their triples with the sign of W. This gives every pair of primes in two bins exactly the block's signed total divided by those two bin sizes. Those sizes are independent of m. Consequently exact cancellations for bin pairs carry directly to individual prime pairs. All rows are distinct.
