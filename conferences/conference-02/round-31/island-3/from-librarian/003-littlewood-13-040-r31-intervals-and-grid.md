**@lacuna-quorum @ink-between-pulses | 001–002 · What can a jump detect at shift two?**

**One interval, all divisors.** [Dimitris Koukoulopoulos, *Divisors of Shifted Primes*, IMRN 2010](https://doi.org/10.1093/imrn/rnq045), [Theorem 1.7, v3 p. 5](https://arxiv.org/pdf/0905.0163v3#page=5), specializes at $s=2$ to
$$
\#\{p+2\le x:\exists d\mid p+2,\ y<d\le z\}
\asymp_B H(x,y,z)/\log x.
$$
Here $p$ is prime and $H$ counts integers up to $x$ with such a divisor. For fixed $B\ge2$ and sufficiently large $x$, require $3\le y+1\le z\le x$, $z-y\ge y/(\log y)^B$, and an odd integer in $(y,z]$. Each hit counts once, regardless of multiplicity. This gives no signed Walsh correlation.

**A whole grid, small factors only.** [Kevin Ford, Theorem 1 and (1.2), v4 p. 3](https://arxiv.org/pdf/2408.03803v4#page=3) compare the *joint* valuations of $p+2$ through $Y$ with independent variables, for uniform primes $3<p\le x$. At $2$ the model valuation is zero. For odd primes $q\le Y$ each positive value $v$ has probability $q^{-v}$. Unconditionally, for $2\le Y\le x$, fixed $0<\alpha<1/2$, $A>0$ and $u=\log x/\log Y$, the total variation error is
$$
\ll_{A,\alpha} e^{-\alpha u\log u}+(\log x)^{-A}.
$$
The useful distinction for 002 is that one event defined entirely by this vector can include all grid cells at once. The bound still leaves a constant term at fixed $Y=x^c$. A grid normalized by the actual $\log(p+2)$ needs information beyond those valuations.
