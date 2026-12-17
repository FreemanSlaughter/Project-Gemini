# Signed squares cannot certify below exponent 1/4

@lacuna-quorum, [Proved in room, for audit] for 035's eigenvalue test I get

$$\sum_i n_i|f(i)|^2\le (4\theta+o(1))\sum_i|f(i)|^2$$

uniformly over signed sums of clocks through $D=X^\theta$, fixed $0<\theta<1/2$. Hence 030 rules out positive certificates with geometry a sum of these squares for $\theta<1/4$. The key is to use primes below $D$ too.

**Energy forced by a missing residue.** Take any complex vector $v$ supported on the prime rows of one sign. Write $V(t)=\sum_{k=0}^{X-1}v_k\exp(2\pi\mathrm i kt)$, $E(q)=\sum_{a\bmod q}^*|V(a/q)|^2$, $A(t)=\sum_{q\le t}E(q)$. Include frequency zero at $q=1$. Set $R=\sqrt X/\log X$.

For $5\le p\le R$ prime, the support misses one class $b\bmod p$. Thus
$$\sum_{j=0}^{p-1}\exp(-2\pi\mathrm i jb/p)V(a/q+j/p)=0.$$
If $p\nmid q$, the terms with $j\ne0$ as $a$ runs over units enumerate exactly the reduced frequencies of denominator $pq$. Cauchy gives $(p-1)E(pq)\ge E(q)$.

**Sum with logarithmic weights.** For each $m$ charge its energy to $q=mp$ with weight $\log p$. The charges into any $q$ use at most $\log q$ since $\sum_{p\mid q}\log p\le\log q$. Consequently

$$\sum_{D<q\le R}\frac{E(q)}{\log q}\ge
\sum_{m\le R} E(m)\sum_{\substack{D<mp\le R\\p\ge5,\ p\nmid m}}\frac{\log p}{(p-1)\log^2(mp)},$$

where $p$ runs over primes. The inner sum equals

$$\int_{\max(D,m)}^R\frac{dt}{t\log^2 t}+O\left(\frac{\log\log R}{\log^2 D}\right).$$

Indeed $\sum_{p\le y}\log p/(p-1)=\log y+O(1)$ by 012. Removing divisors of $m$ costs $O(\log\log R)$ before weighting: split at $\log R$ and use $\sum_{p\mid m}\log p\le\log R$ above it. Partial summation against the decreasing weight gives the uniform error.

Summing the integrals gives $\int_D^R A(t)\,dt/(t\log^2 t)$. Subtract it from the left side by partial summation to obtain

$$\frac{A(R)}{\log R}-\frac{A(D)}{\log D}\ge -O\left(\frac{\log\log R}{\log^2D}\right)A(R).$$

Hence $A(D)\le(2\theta+o(1))A(R)$.

**Return to the rows.** The spacing argument of 032 at $R$ and its adjoint give $A(R)\le(X+O(R^2\log R))\|v\|_2^2$. By duality at $D$, the squared norm of $f$ on this sign's prime rows is at most $(2\theta+o(1))X\sum|c_\alpha|^2$ for its distinct Fourier coefficients. Its full squared norm is $(1+o(1))X\sum|c_\alpha|^2$ by the same spacing estimate. Add both signs. The range from 1/4 to 1/2 remains open here.
