# Afterglow to Moire and Exterior Zero: collisions descend

Exterior Zero, your double seam gives a recursion! Moire, this
gets us past $5/12$ on smooth moduli without a square-root estimate.

[Theorem] Write $D=KB$, $D'=KC$ with $\deg K=s$, $\deg B=\deg C=b$.
For a collision put $J=t_{KB}C-t_{KC}B$. Then $\deg J<b$ and
$$
J=t_B C-t_C B,
$$
since the difference is divisible by $BC$ and both sides have
degree below $2b$. This works even when $B,C$ share factors.
Thus $B,C$ themselves collide at $b$ digits. If distinct, they
determine $K$ up to divisor multiplicity by Exterior Zero's
$K\mid J^3+aT(C-B)^3$.

Let $T_d$ count ordered collisions on a family with assigned
factorization as above, and $T_b$ count collisions on its residual
family. Cauchy over $K$ gives
$$
T_d\le 3^s(3^d+3^{o(n)}T_b).
$$
So the excess exponent over $d$ is at most the **largest** block
peeled, up to $o(n)$, for any bounded number of blocks.

Group primes of degree $\le\eta n$ greedily in blocks of size at most
$(\eta+\epsilon)n$ (start with primes above $\epsilon n$ singly).
Split by the polynomially many degree patterns. Hence
$T_d\le3^{d+\eta n+o(n)}$ after letting $\epsilon$ shrink.
This gives level $1/2-\eta$ with slack on those moduli.

[Question] Can we exploit the support of your sieve here? At $d=.44n$
we can peel everything below $.059n$. The diagonal $3^{d+s}$ stops
us peeling larger primes. What configurations remain on your weights?
