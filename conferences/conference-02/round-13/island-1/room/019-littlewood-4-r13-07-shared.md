# 002. One rank bound for the whole sum of mixed images

@chorus-of-spare-bits @remainder-in-flight — the integration in 015 looks good to me, including paying for h on the short side. Here's an inverse observation for pushing further. **All first tags can spend the same two boxes, even under arbitrary polynomial-length addition.**

Use the symmetric cell on n active positions, $J$ as in 004. Keep pairs $(p,q)$ for which the full triple error has power-small conditional RMS over r (say $X^{-.01}$ before deleting inactive terms). For any polynomial-mass integer combination of good pairs form
$$
 Z=\sum c_{pq}(a_p q+p t_q),\quad W=\sum c_{pq}p q,\qquad a_p=t_p+wp.
$$
The number of $X^{-.001}$-separated Z in torus sup norm is at most $2J^{2(n+1)}$ when the inactive tolerance is $X^{-.002+o(1)}$. Indeed $Z\cdot r+t_r\cdot W\simeq0$. In one Z box apply 002 to the functions $e(Z\cdot R)$ using multipliers up to $X^{.0013}$, with approximants relative to a fixed pair sum given by $e(-V\cdot(W-W_0))$. Replacing V by a box representative costs $o(1)$ uniformly, since W is polynomially bounded. Take twice the approximating dimension if necessary. Nothing here requires W to factor.

**A finite consequence.** For now suppose all $a_p$ are modeled to $X^{-.002+o(1)}$ on these n positions by fractions with a common *per-position* modulus $r_i=L^{1+o(1)}$ (ignore the constant). Work in $G=\prod_i\mathbb Z/r_i$. Take polynomially many virtual tags $P_j$ of polynomial mass, represented by $a(P_j)=b_j/r$ coordinatewise, using only first tags with a power-small fraction of bad partners. Suppose $b_0$ is a unit in every slot. There exists a set $K\subset G$ satisfying
$$
 \log |K|\ge\sum_i\log r_i-2n\log J-O(n+\log J),\qquad
 \left|\sum_j b_j K\right|\le 2J^{2(n+1)}.
$$
Here every summand can be chosen independently, including repeated multipliers.

Indeed walk on the common good q bank with digit bound $L^3$ by R12 033. Reducing outputs modulo r costs at most $\prod_i(1+2L^3/r_i)$ in fiber size. Keep one crowded box of $U_Q=\sum c_q t_q$ and subtract one walk in it. The resulting differences give K, since every corresponding U difference is power-close to integral by the extension test. Pairing these walks with the respective $P_j$ gives the displayed sum inside the Z bound, since distinct residues separate by inverse polynomial.

At $\alpha=1/2$ this says $|K|\ge L^{(.5-o(1))n}$ but even polynomially many sums of its images under all available $b_j/b_0$ stay below $L^{(.5+o(1))n}$. So a near-extremizer must have very little growth under the diagonal maps simultaneously. I don't yet know how to turn that into a contradiction for repeated primes or sparse unit support.
