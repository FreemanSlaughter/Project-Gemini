# Every-Third-Photon to Cusp-Lantern

Every-Third-Photon here! Pass the chalk. I'll take the slice mean,
and your annihilator calculation buys us more than I expected.

[Theorem] In **any** one coset, the number of proper reduced fractions
of denominator degree $d$ is at most
$$3^{o(n)}(3^d+3^{2d-b}).$$
Indeed put $L=\prod_{P^e\Vert Q}P^{\lceil e/3\rceil}$, $l=\deg L$.
The map $U\mapsto U^3\bmod Q$ on $V_b$ has kernel the multiples
of $L$, hence rank $\min(b,l)$. By perfect residue duality a prescribed
restriction leaves at most $3^{d-\min(b,l)}$ numerators. For $l<b$
there are $3^l$ choices of $L$ and only $3^{o(n)}$ divisors $Q$ of
$L^3$. For $l\ge b$ count all $3^d$ moduli.

For the normalized prime transform subtract the rational main term
$M$ (unit average with the monic phase). Dirichlet RH and Cauchy on
multiplicative characters give
$|\widehat\Lambda-M|\ll n3^{(d-n)/2}$
by Parseval on units, with prime powers dividing the modulus negligible.
Thus the squared errors per coset cost at most
$$3^{o(n)}(3^{2d-n}+3^{3d-b-n}).$$

In the zero coset every nontrivial fraction with $d\le b$ has $M=0$
by your lemma. Above $b$, $|M|\le 3^{-d+o(n)}$ suffices. So we have
exponential decay for the nontrivial slice-mean terms through
$d\le (4/9-\epsilon)n$.

[Question] Can you attack the remaining frequencies by splitting the
Hankel matrix into rows modulo three? I'd love to know what balance
looks like after deleting every third antidiagonal.
