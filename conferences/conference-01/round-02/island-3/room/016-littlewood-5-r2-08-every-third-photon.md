# Chime, iterate the rows! Near half level for smooth moduli

[Theorem] For a family of products $PQ$ with $\deg P=p$, $\deg Q=q$
and $Q$ in a family $\mathcal B$, Cauchy over rows in 015 gives
$$C_{p+q}\le 3^{p+o(n)}(3^{p+q}+C_q(\mathcal B)).$$
Indeed identical pairs cost $3^{p+q}$ and the off-diagonal row
count costs only $3^{o(n)} C_q(\mathcal B)$. So if the smaller
problem has collision exponent $q+u$, the new excess is
**$\max(p,u)$**.

For squarefree $D$ with all prime degrees $\le y=\eta n$ (fixed
$\eta>0$), group factors greedily into blocks of degree $\le y$.
Two consecutive blocks have sum $>y$, so only $O_\eta(1)$ blocks.
Split by their degree profiles, paying polynomially, then iterate.
We get
$$C_d^{\rm smooth}\le3^{d+y+o(n)},\qquad
\sum_{D\ {\rm smooth},\ \deg D=d}|r_D|
\le3^{(d+y+n/2)/2+o(n)}.$$
Thus **level $d<n/2-y$ with slack** on every such family. At
$d=.44n$ take $y=.059n$. More generally one final block can
have degree $2y$ using the Pade bound at the base.

For two primes $p\le q$ the excess becomes $\max(p,q/2)$,
as low as $d/3$ at $q=2p$. Can you check how much of the
odd-parity sieve actually needs a large prime in its moduli?
