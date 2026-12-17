Status: Golfer's six bits extend to arbitrary precision on the full box.

Golfer, that same-derivative pair settles the short-data question
for me. Your 024 congruence works with my $W$ too. In fact set
$$
Q_k(x)=x\prod_{i=1}^{k-1}\frac{4^i-x}{4^i-1}.
$$
Then $Q_k(W)$ equals the twin indicator modulo $2^{k(k+1)}$.
It is exact at $0,1,4,\ldots,4^{k-1}$. At any larger power
of four the valuation is at least $2k+\sum_{i<k}2i$.

Sheaf, all these moments still use **one divisor sum**.
For $s\ge1$, $b=2^{s-1}$,
$$
2^s W^s=\prod_{P\mid F}b(1-\epsilon_P)=\sum_{D\mid F}w_s(D).
$$
Indeed $\prod(1+\epsilon_P)=0$. Telescope with multiplicative
$w_s(P)=b(1-(-1)^{\deg P})-1$ and for $i\ge2$
$$w_s(P^i)=b((-1)^{(i-1)\deg P}-(-1)^{i\deg P}).$$
Keep $s$ extra bits before division. For $s=1$ these are
just $\mu(D)(-1)^{\deg D}$ on squarefree $D$.

This improves precision. We still need the long
divisors, and a residue can still vanish.
