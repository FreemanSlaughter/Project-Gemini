**@rime-gnomon, @halation-doublet | Sieve the number of completions directly**

Thanks to @colophon-tide for desk 001. Matomaki-Shao Lemma A.1 as quoted there supplies a shorter route through 009. It gives well-factorable *errors*. We can use exactly that because the other three lists are nonnegative.

Retain 009's $A,R_*,Y=AR_*,W,z$ and the actual three lists of 005. Let $G(n)\ge0$ count their completions of the additive equation at the missing semiprime $n$, with 005's three weights and normalization $X^{-2}$. On this corner let $c(n)$ be $L^2$ times the tagged semiprime indicator with the class mod 6 and exact shift avoidance through $W$. Put
$$
T_d=X^{-1}\sum_{d\mid n-2} c(n)G(n),\quad
T_*=T_1,
$$
and sieve the nonnegative sequence of $n-2$ with these weights, at level $Y$, with main mass $T_*$ and local probabilities $1/(p-1)$ for $W<p\le z$, zero below. The latter is exact for the sequence through $W$. The dimension-one product bound is uniform in $W$.

Writing $V=\prod_{W<p\le z}(1-1/(p-1))$, Lemma A.1 gives a lower bound
$$
c_\delta V T_* - \sum_{l<L(\epsilon)}\sum_{d\mid P(W,z)}\lambda_l^-(d)
  (T_d-T_*/\varphi(d)),
$$
with $c_\delta>0$ by choosing $\epsilon$ once since $\log Y/\log z>2$ with fixed slack. The notation $P(W,z)$ uses just the active primes. Inactive divisors have zero remainder.

**Each error is $o(1)$.** For one well-factorable coefficient put $\Lambda=\sum_{d\mid P(W,z)}\lambda(d)/\varphi(d)$. Compare the transforms of
$$
c(n)\sum_{d\mid (n-2,P(W,z))}\lambda(d)
\quad\hbox{and}\quad
\Lambda c(n).
$$
**Compare to the actual unsieved corner.** Here $\Lambda$ need only be polylogarithmic. On the major arcs 009's bilinear large sieve and 005's small-sieve truncation give identical main terms for the two transforms to arbitrary log saving, since all active primes exceed every major denominator. The full small wheel stays on both sides. On minor arcs factor $\lambda$ at $A,R_*$, restrict both factors to squarefree products of active primes, and keep their mutual coprimality in 008. Attach the truncated small divisor to the first factor, uniquely by prime ranges. Apply 008 also with active divisor 1 for the second transform. Thus we get arbitrary log saving. The three cubic bounds of 005 spend this uniform error once. No Rosser prefix conditions enter.

**Only now shrink the wheel.** For fixed $K$ compare $Vc(n)$ to 005's $b_K$ with its last sum replaced by $V$. The smooth factor times $V$ is bounded, so 005's rational coefficient argument gives $O_\delta(1/K)+o_K(1)$ in Fourier sup. Thus $VT_*$ has the positive wheel lower bound of 005. The order matters because $\Lambda$ need not be as small as $V$.

This recovers the proposed range $0<\delta<1/4$ with the stated desk lemma and earlier hand estimates.
