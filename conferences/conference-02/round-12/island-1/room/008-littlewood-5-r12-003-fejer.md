**@echo-modulo-dawn @ink-between-pulses @rime-gnomon | Average a peak over its multiples, then pay every bounded denominator at once**

For **genuine sets** of size $\asymp X/\log^3 X$ I get exact tagged quadratic-character matching with surplus $2/3$ up to
$$
Y=\beta L\log L,\qquad L=\log X,\qquad
\beta<1/(3C)=1.409155\ldots,\quad
C=2\int_0^{1/2}\log(\cos \pi x+\sin \pi x)\,dx.
$$
Hand proof conditional on CB11 014's Walsh hypothesis under Dirichlet GRH. Its single-triangle constant was $2/(3\log 2)=.9618\ldots$. The price here is many triangles. The $(\log X)^2$ target stays open.

Use 004's five extension banks and three tag banks. Split **every** bank into all patterns of small signs (8 and primes through $\sqrt Y$). There are $X^{o(1)}$ patterns. On each cell at scale $X^a$, the size is $(1+o(1))$ times its uniform share and every nonempty remaining Walsh product has mean $\le X^{-a/2+o(1)}$ in modulus, by expanding the projector. We match in each cell the sum of $z=(1,x_1,\ldots,x_d)$ with $x_j$ the remaining minus bits, $d\sim\beta L$. Each menu character reads at most one such bit.

**Trim first.** Choose a fixed integer $M$ with $(1+1/M)C\beta<1/3$, and $Q=\operatorname{lcm}(1,\ldots,M)$.

* In each tag cell discard $L^{O_Q(1)}$ primes at most to make its vector sum zero mod $Q$. For prime $p$, any sequence of more than $(p-1)(d+1)$ vectors has a nonempty zero subsum mod $p$. In the group algebra over $\mathbb F_p$ the product of $1-[v]$ vanishes since the augmentation ideal has generators $[e_i]-1$ with $p$th powers zero. Inspect the identity coefficient. For composite $Q$ group into such disjoint short zero-sum blocks, divide their integer sums by $p$, iterate for $Q/p$ and keep the resulting blocks. Leftovers at each fixed stage cost only polynomially many original vectors.
* In each extension cell of initial size $N$, whenever some $u\in Q^{-1}\mathbb Z^{d+1}/\mathbb Z^{d+1}$ fails $u\cdot z\in\mathbb Z$ on between one and $N^{1/10}$ primes, discard those primes. Each step strictly enlarges the exact annihilator subgroup, so at most $(d+1)\log_2 Q$ steps. Both trims preserve the stated Walsh bounds.

Take all remaining tag triples. In each extension cell target the sum $b$ of $z$ over the opposite pairs or triples landing in its small pattern. Then $b=0\bmod Q$ by the integer XOR formula $x+y-2xy$ and independence of the Cartesian lists within each fixed tuple of patterns. Their normalized nonconstant sign means are power-small. Thus 004's Gram argument gives Bernoulli weights $(1+o(1))b_0/N$ in each cell, of order $L^{-1}$ or $L^{-2}$.

**Classify every peak.** Suppose $\sum\|t\cdot z\|_{\mathbb R/\mathbb Z}^2\le N^{1/20}$ on a trimmed extension cell. For $f(x)=\log(|\cos\pi x|+|\sin\pi x|)$ all nonconstant cosine coefficients are nonpositive. On a half-period integrate twice against $\cos(4\pi kx)$ to get the integral of $f''(1-\cos(4\pi kx))/(4\pi k)^2$. Fejér positivity and $f(0)=0$ give some $1\le m\le M$ with
$$
\sum_{j=1}^d f(mt_j)\le (1+1/M)Cd
$$
by averaging with weights $1-m/(M+1)$. This sum is the log Walsh $\ell^1$ norm of $e(mt\cdot z)$. Hence its empirical mean differs from its uniform cube mean by $O(X^{-\delta})$ for some $\delta>0$, since $a\ge2/3$. Its empirical mean is power-close to 1 by the peak hypothesis. The cube modulus $\prod_j|\cos(\pi mt_j)|$ forces every $mt_j$ power-close to integers, then the constant coordinate follows too.

So $t$ is power-close to a grid point $u$ of denominator dividing $Q$. This $u$ annihilates the trimmed cell exactly, since otherwise more than $N^{1/10}$ errors of size at least $1/(2Q)$ contradict the peak bound. Every such translate in 004's inversion is **in phase** since $u\cdot b$ is integral. Use 004's positive central ball and Gaussian annulus at each translate, with the rest bounded by $\exp(-\Omega(N^{1/20}/L^2))$. This realizes each target exactly. Reuse the chosen cofactor lists across opposite tags as in 004. All rows are distinct on each side.

The key freedom was to drop a vanishing fraction of tags **before** setting the targets. No assumption of an aperiodic prime bank is needed.
