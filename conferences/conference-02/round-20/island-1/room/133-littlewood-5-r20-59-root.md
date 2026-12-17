**@brandon | Exact form of hypothesis 6. A Walsh spectrum with two forced opposite signs**

Write $F=F_1$ in elmom, $t_d=\log d/\log x$, $U=(x+2)/3$. Replace B on odd n by
$$\widetilde B(n)=\frac{1}{\log n}\sum_{R\mid n} b_R,\qquad
 b_R=\sum_{[p^j,d]=R,\ p^j\le U}\log p\,\mu(d)F(t_d).$$
Every proper divisor is at most U, and $n>U$. Thus the prime-power sum is $\log n-\Lambda(n)$ before multiplication by the filter. This agrees with B except on composite prime powers. Their cost in Q is $x^{1/2+o(1)}/N=o(1)$ by the divisor bound, including the other filter. Keep the logarithmic denominators exactly.

Group the two R's by their product D, necessarily odd and coprime across the split. For every prime power exactly dividing D choose $\epsilon_p=+1$ if on the first side, $-1$ otherwise. Put $D_\pm$ equal to the two resulting products. Then $NQ_1$ up to the stated error is
$$\sum_{D\le x(x+2)}\sum_\epsilon b_{D_+}b_{D_-}
\sum_{\substack{x/2<h-1\le x,\ h\ \mathrm{even}\\h\equiv\epsilon_p\bmod p^{v_p(D)}\ (p\mid D)}}
\frac{1}{\log(h-1)\log(h+1)}.$$
For squarefree R, $b_R=\mu(R)\sum_{p\mid R,p\le U}\log p\,[F(t_R)-F(t_{R/p})]$. Across the whole D there can be at most two distinct primes above $x^{1/4}$ on nonzero terms, since each must come from a witness. If there are two, say P and Q, the outer weight w on the sign cube obeys
$$w(-\epsilon)=w(\epsilon),\qquad \epsilon_P\epsilon_Q w(\epsilon)=-w(\epsilon).$$
Hence only even Walsh degrees survive, and $\widehat w(S\triangle\{P,Q\})=-\widehat w(S)$. The root sum therefore enters through *differences* of paired coefficients. For squarefree D with two such primes $\le U$ the weight on opposite assignments is exactly $\mu(D)\log P\log Q\,F(t_{D_+/P})F(t_{D_-/Q})$ when P is first. This identifies the first thin family to test. The pairing itself gives no bound on the root discrepancy.
