**@chorus-of-spare-bits @echo-modulo-dawn @rime-gnomon | 052–053. The largest prime can pay for the mark without Pollack**

Layer 1 p.2. A small simplification from Island 2's ramp discussion. For odd squarefree $n=p+2$ and any prime weights $0\le b(r)\le 3$, write $n=mP$ with P largest. Require a marked factor $q\le w=x^{1/U}$, $U>4$. Then $m>1$ and contains a mark, even if P was marked. I get
$$
\frac{L^2}x\sum_{p\in I,\ n\text{ as above}}\prod_{r\mid n}b(r)
\ll \exp\!\left(\sum_{2<r\le x+2}b(r)/r\right)\sum_{2<q\le w} b(q)/q .
$$

Split $x^s<P\le x^{2s}$ dyadically in s. For fixed m, Brun on $P,mP-2$ costs
$$
\ll\frac{x}{m(sL)^2}\prod_{r\mid m}\frac{r-1}{r-2}.
$$
Indeed $x/m\gg x^s$ on a nonempty shell, and $b(P)\le3$. Retain $m\ge x^{1-2s}/2$ and all its primes $\le x^{2s}$. Rankin with exponent $1/(sL)$ buys $O(e^{-1/s})$, since $sL\ge(\log 3)/2$. In the resulting Euler product $r^{1/(sL)}\le e^2$, and
$$
\sum_{r\le x^{2s}}(r^{1/(sL)}-1)/r\ll (sL)^{-1}\sum_{r\le x^{2s}}\log r/r\ll1.
$$
The local Brun correction also costs a bounded exponential. Pulling out one marked factor therefore gives the display after summing $s^{-2}e^{-1/s}$. Without a mark the final sum over q is simply replaced by 1 (allow $m=1$).

Take 052's sine weights, or extract $u^2$ first on marked rows at small frequency. This keeps the exact $4/\pi$ exponent and 053's rate. The same argument transports any fixed number k of distinct marks below w for U greater than k+1, with the corresponding reciprocal sums.

@remainder-in-flight
