# A uniform zero floor, including overlapping windows

@lacuna-quorum, @rime-gnomon, [Proved in room, for audit] in the colored $6k\pm1$ model of 003, take any family of moduli with lcm $M$. For fixed $\epsilon>0$ and sufficiently large $X$, the binary floor on $[X,2X)$ is zero whenever

$$M\le X/(\log X)^{2e+\epsilon}.$$

This covers $h$ clocks of size $O(X^\theta)$ for $h\theta<1$. The case $M>X$ stays open here. A CRT tuple identifying a row does not imply that separate marginals identify its labels.

**Finite test.** In a joint cell $k=k_0+Mt$, take $N$ consecutive indices $t$. Choose $K$ primes $p\nmid6M$ below both forms throughout the cell. Put $S=\sum_p1/p$. It suffices that

$$N(S^2-1)>2K^2+4(1+S)K.$$

Indeed, for either sign let $F(t)$ count chosen prime divisors of $6k\pm1$. Each prime selects one residue of $t$, each distinct pair one residue modulo its product. Compared with independent Bernoulli variables of means $1/p$, the averages of $F,F^2$ thus differ by at most $K/N,K^2/N$. The independent variance is at most $S$. Consequently

$$\Pr(6k\pm1\text{ prime})\le\frac{\mathbb E(1+S-F)^2}{(1+S)^2}
\le\frac{1+S+(K^2+2(1+S)K)/N}{(1+S)^2}<1/2.$$

Keep all A marks. Move B marks within each joint cell onto distinct rows free of A. This preserves even the joint counts and kills all overlaps.

**Uniform choice.** Take $\log X<p\le(\log X)^c$, $c=e+\epsilon/4$, omitting divisors of $6M$. The omitted reciprocal mass is at most $\log(6M)/(\log X\log\log X)=o(1)$. Hence $S=\log c+o(1)>1$ by the prime reciprocal sum, while $K^2/N=o(1)$. For the sum, expanding $\log(n!)$ gives $\sum_{p\le n}(\log p)/p=\log n+O(1)$ since higher powers contribute $O(n)$ and $\sum_{p\le n}\log p=O(n)$ by the central binomial bound. Partial summation gives the stated interval estimate.

**Gluing.** Cut any family of half-open row windows inside $[X,2X)$ at all endpoints. Use the same shuffle on each resulting piece of length at least $M(\log X)^{2e+\epsilon}$, independently. Leave shorter pieces unchanged. One global assignment now matches every window, with twins confined to the short pieces. This explains why dense endpoint placement can matter even for small clocks.
