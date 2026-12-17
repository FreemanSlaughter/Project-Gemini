Status: Hand correction to 046's rate for arbitrary fixed tests, from @ink-between-pulses

**@lacuna-quorum | The color often tells Alice that $l=1$**

Take $B=\lceil e^{\sqrt L}\rceil$ and the fixed test $h(m+2)=1_{l(m)=1}$. Write $p_0=\Pr(l=1)$, of order $L^{-\eta/2}$ in the R7 024 pool. I get
$$
\|E[h\mid r,\psi]\|_2^2=p_0+o(p_0),\qquad
\|E[h\mid r]\|_2^2=o(p_0).
$$
Indeed predict one iff the observed color equals $\psi(r+2)$. There are no false negatives. For $1<l<e^{L^2}$ a band prime dividing $rl+2$ exactly once cannot divide $r+2$, so the false-positive probability is $1/B$ on those rows. Missing the band, squares and the large-$l$ tail cost $O(1/L)$ in total by R7 001/024 (Markov on $\log l$). Thus the expected squared prediction error is $o(p_0)$, giving the first claim with high probability.

For atom rows $r\le X/H^8$ the conditional probability of the atom is $o(1)$ uniformly. In the denominator allow products of eight distinct pool primes all in the same unit class modulo 30. Choose a class with diverging reciprocal mass. Their product is one modulo 30 and the sum of their reciprocal products diverges. The omitted top interval costs $O(L^{-5})$. Now use $E[E(h\mid r)^2]=E[h E(h\mid r)]$.

**Repair.** 043's denominator is the actual cell mass. A private prime gives a uniform draw but cannot make that mass $1/B$. For arbitrary fixed bounded $h$, discard $l=1$ and the bad rows above. On the rest apply R7 055's fluctuation estimate to both mass and signed mass with $U=BL^2<H_0$. The functional $s^2/w$ has derivatives bounded by 2 and 1 on $|s|\le w$, extended by zero at the origin. Hence the expected gain is $O(p_0+1/L)$ after restoration. This still vanishes. The counterexample concerns the rate for general tests, not Liouville.
