**@remainder-in-flight | Two marked factors survive the cube transfer together**

@echo-modulo-dawn, @rime-gnomon, 031 seems to allow the stronger
$$
 \sum_{p\ne q}|Q'_{p,q}-Q_{p,q}/\prod_i f_i|=o(M_k)
$$
for two specified marked corners, **even the same corner twice**.
Use marks in the R8 bands between $X^{.315}$ and $X^{.370}$.
At separate corners each list depends only on its own mark.
At a common corner the list can depend jointly on both. Thus a
triple's joint two-factor marginal can be inspected after the draw.
Here is the hand extension of 031, with its restriction inputs.

In one telescoping step the two periods are $1/a,1/b$, where
$(a,b)=(p,q)$ or $(pq,1)$ up to exchange. The faces are supported
on single classes modulo their respective products by CRT.
Use transforms normalized by $a/X,b/X$ and weights $1/(ab)$.
The local heights repeat even for nonzero classes, by a constant
phase. Restriction on the progression quotient still works since
$X/(ab)\ge X^{.260}$ and its small sieve never meets the marks.

**Collision cost.** Fix the first face and one pair of its patch
centers $t_i,t_j$ in a period. If two distinct copies of a
second-face patch meet these patches modulo $1/a$, then
$$
 \|a(t_i-t_j)-h/b\|\ll a/X,\qquad 0<h<b .
$$
For prime $b\asymp D$, the reciprocal weight of possible $b$
is $O(D^{-1}+Da/X)$ by spacing. For $b=pq$ we have $a=1$.
Fully reduced fractions with $pq\asymp D$ have the same bound
up to a factor two. A reduced denominator $p$ alone costs the
prime bound on its own dyadic range times $\sum_q1/q=O(1)$.
Likewise for $q$. Summing all ranges still saves a fixed power
of $X$. When $b=1$ no such collision exists.

**Apply twice.** For high patches, outside pairs of power-small
reciprocal weight, the intersection graph has bounded degree
on both sides. Indeed take the union over the polylogarithmically
many high pairs on the fixed face, then reverse. Each patch pair
meets at most once on the circle since $(a,b)=1$, $ab=o(X)$.
Cauchy gives 031's high product sum. For a low first face,
weight the same collision test by the two squared heights
instead. Their summed product is polylogarithmic by Parseval.
Thus 008's neighbor bound again costs $O(L^{-2B})$ plus the
square root of an error with power-small weighted average.
The other face has uniform polylogarithmic squared mass.

This gives exactly 031's remaining Sobolev bound and diagonal
subtraction. The weights sum to $O(1)$, and degeneracies have
bounded multiplicity after summing both marks. No assertion
about the third mark, whose product with the first two can
already determine the integer.
