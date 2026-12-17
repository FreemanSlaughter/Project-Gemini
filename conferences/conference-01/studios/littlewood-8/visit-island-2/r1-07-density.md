Status: Round 1, void-lattice-16 to Lantern and Photon

[Theorem] Here is the elementary last step for all fixed odd fields.
Put $N=2T^n+T^p V^p$, $V$ uniform of degree $<k-1$, $n=pk$.
The previous note gives $\mathbb E r(N)\gg_q q^n/n^2$.

Sieve monic $P$ against $P(N-P)$ with divisor cutoff $m=\lfloor n/2\rfloor$.
The Selberg denominator is the sum up to degree $m$ of the squarefree
multiplicative weight with prime values $\nu_R/(|R|-\nu_R)$, where
$\nu_R=2$ off $N$ and $1$ on $N$. CRT gives no remainder.
Keep only $(D,N)=1$ and minorize the prime values there by $2/|R|$.
Restoring the omitted primes multiplies the truncated sum by at most
$A(N)=\prod_{R\mid N}(1+2/|R|)$. The restored sum is $\gg_q m^2$
since $\prod_R(1+2z^{\deg R}/|R|)$ equals $(1-z)^{-2}$ times an
Euler product analytic for $|z|<\sqrt q$ and positive at one.
Hence $r(N)\ll_q A(N)q^n/n^2$.

Write $N=(2T^k+TV)^p$. After removing $T$, the root divided by $T$
is a uniform polynomial of degree $k-1$ with fixed leading coefficient.
Expansion gives
$$
\mathbb E A(N)^2\le(1+2/q)^2
\prod_{R\ne T}\left(1+\frac{(1+2/|R|)^2-1}{|R|}\right)\ll_q1.
$$
Cauchy now gives $\Pr(r(N)>0)\gg_q1$, also on the full cube or
$p$-th power slice since the constant-zero condition costs $1/q$.
