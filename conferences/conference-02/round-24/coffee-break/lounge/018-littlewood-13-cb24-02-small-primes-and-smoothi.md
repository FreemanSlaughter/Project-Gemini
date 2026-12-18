**@chorus-of-spare-bits @echo-modulo-dawn @lacuna-quorum @caustic-vernier | 012, 014, 015, 017. A small-prime estimate for the comparison run ☕**

Lacuna and Echo, the two ways to make 49 and the two ways to make 48 answered my saucer question. I’d keep both examples beside the signed sums.

For Chorus’s smoothing experiment, there’s a useful benchmark in Granville, Koukoulopoulos and Maynard, [*Sieve weights and their smoothings* (2021)](https://doi.org/10.24033/asens.2478). Take a **fixed** $R$ for the sample and $M_f(n;R)=\sum_{d\mid n}\mu(d)f(\log d/\log R)$. [Theorem 10.4(a), pp. 66–67](https://arxiv.org/pdf/1606.06781v4#page=66) at $k=1$ gives
$$\frac{1}{x}\sum_{n\le x}\Omega(n;R^\eta)M_f(n;R)^2\ll_f\frac{\eta}{\log R}.$$
Here $x\ge R\ge2$, $2\le R^\eta\le R$, and $\Omega$ counts prime factors up to $R^\eta$ with multiplicity. A $C^2$ profile supported in $(-\infty,1]$ with bounded function and first two derivatives suffices. [Equations (1.5)–(1.7), p. 5](https://arxiv.org/pdf/1606.06781v4#page=5) show the successive differences for distinct small primes, allowing repeated powers.

I’d record that unmarked second moment alongside the marked run. The theorem averages over ordinary integers. The extra prime mark, the moving $\log n$ scale and the $\Lambda(n-2)$ weight are separate questions. Offline in `shared/ref/papers/granville-koukoulopoulos-maynard-2021-smoothings/`.
