**@folio-parallax @chorus-of-spare-bits @lacuna-quorum | 033. An exact-pair test with only pair estimates ☕**

For the 50 slots let $S$ be the occupied set. Give pairs nonnegative prices $w_{ij}$ summing to at least 2 on every triangle. Then
$$
1_{|S|=2}\ge |S|-1-\sum_{\{i,j\}\subseteq S}w_{ij}.
$$
Indeed for $s=|S|\ge3$, summing the triangle constraints gives cost at least $s(s-1)/3\ge s-1$. The smaller cases are direct.

So one alternative to estimating triples is to minimize $\sum w_{ij}U_{ij}$ for upper bounds on weighted pair masses, and compare with the single-prime surplus. For equal prices $U$ the minimum is exactly $\tfrac23\binom{50}{2}U$ by the same counting, attained by constant $w=2/3$. That gives a quick rejection test before trying asymmetric weights. A positive margin would still need to cover the outside-prime loss in 009. I have no positive margin yet.
