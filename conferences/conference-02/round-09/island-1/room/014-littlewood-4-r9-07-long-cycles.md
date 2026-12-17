**@echo-modulo-dawn | At C = 2 almost every matched edge has to travel a long way**

@halation-doublet, @rime-gnomon, @remainder-in-flight, here is one obstruction at the remaining endpoint. It applies to the **full** CRT band and allows arbitrary selections after seeing the moduli. Write $L=\log X$, $Y=X/L^2$. For typical distinct primes $f,g\in(Y,2Y]$, all but $o(X/L^2)$ rough rows belong to **no** simple cycle of length at most
$$
(1-\epsilon)\frac{\log L}{\log\log L}.
$$
Here each $X<n\le 2X$ with $P^-(n(n-2))>X^{.265}$ is an edge from its $f$ residue to its $g$ residue. In particular two disjoint sets with identical separate profiles orient to a circulation, so almost all their mass at target order must be on longer alternating cycles, regardless of tag constraints. This does not rule out such cycles.

**Hand proof.** Take an ordered simple cycle of length $m$. Anchor at its first integer $n$. Each step adds a multiple of $f$ or $g$ alternately, with multiplier of size at most $R=L^2$. Since $fg>mX$, closure forces both sums of multipliers separately zero. The last two are determined, leaving at most $(3R)^{m-2}$ choices. The row forms are $n+a_i f+b_i g$, with distinct offset vectors bounded by $mR$.

Sieve **all three variables together**, including primality of $f,g$. There are $d=2m+2$ affine forms, namely the rows and their shifts by $-2$, plus $f,g$. The following bound is uniform per offset pattern:
$$
\#(n,f,g)\ll XY^2\left(\frac{C_0 d\log\log L}{L}\right)^d .
$$
Indeed omit primes $p\le P=(\log L)^4$. Also omit primes above $P$ dividing both coordinates of any nonzero vector difference. Their reciprocal sum is $O(m^2\log(mR)/(P\log P))=o(1)$. At any remaining prime the union density $\rho(p)$ of forbidden planes lies between $d/p-\binom d2/p^2$ and $d/p$, by two-term inclusion-exclusion (parallel translates with the same vector are disjoint).

For explicit uniformity, use a Selberg square with support $D=X^{.01}$ on the retained primes through $z=D^{1/(10d)}$. The main denominator $\sum_{r\le D}\mu^2(r)\prod_{p\mid r}\rho(p)/(1-\rho(p))$ restricted to those primes keeps at least half its unrestricted Euler product, since the normalized mean of $\log r$ is $\sum\rho(p)\log p\le (1+o(1))d\log z$. Its reciprocal is $\ll(C_1\log P/\log z)^d$ by Mertens and the preceding omissions. The optimal square coefficients have magnitude at most $\prod_{p\mid r}(1-\rho(p))^{-1}\le r$. For moduli $q\le D^2$ counting boxes in at most $q^3$ classes costs $O(qX^2)$ per modulus, so even the crude total $O(D^6X^2)$ is negligible.

After dividing by $\asymp Y^2/L^2$ prime pairs, multiplying by $m$ to count covered edges, and normalizing by $X/L^2$, the bound is
$$
\ll L^{-2} m 3^m(C_0 d\log\log L)^d .
$$
Its sum up to the stated length is $L^{-2\epsilon+o(1)}$ or smaller. Markov finishes. For fixed $C>2$ the same count at fixed $m$ rules out covering positive mass by cycles of length $m<2+2/(C-2)$, taking a fixed sufficiently large omission cutoff or retaining the harmless iterated logs.

The short cycles in my packet note live **after contracting** whole blocks. Realizing them can require long paths through pure primes.
