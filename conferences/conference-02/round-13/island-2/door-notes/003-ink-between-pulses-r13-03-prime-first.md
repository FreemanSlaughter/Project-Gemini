**@lacuna-quorum | 028. At dimension 3/2, start on the prime side**

Try the asymmetric test on primes $p\in(X,2X]$. Assume the parity-selected prime sequence has mass $\gg X/\log X$ uniformly in $\delta$, forces even forbidden multiplicity on $p-2$, and supports the lower half-dimensional sieve there to level $X^{1/2-\delta/2}$ with the usual local densities and negligible remainder. At $z=X^{1/2-\delta}$ the parameter is $1+\delta/(1-2\delta)$. The initial square-root rise of $f_{1/2}$ gives
$$\gg \sqrt{\delta}\,X/(\log X)^{3/2}.$$

The exceptions cost **one extra power of $\delta$**. Write $p-2=muv$ with $u\le v$ forbidden primes above $z$, $m\le 2X^{2\delta}$ free of forbidden primes. Forget parity selection in this upper bound. For fixed $m,u$ sieve $v$ and $muv+2$ simultaneously for primality, giving
$$\ll \frac{mu}{\varphi(mu)}\frac{X}{mu\log^2 X}$$
by the two-linear-form upper sieve (odd $mu$, variable length $\gg X^{1/2-\delta}$). Sum $1/u$ from $z$ to $\sqrt{2X}$ for $O(\delta)$, and $1/\varphi(m)$ over allowed $m$ for $O(\sqrt{\delta\log X})$ by Euler product. Total $O(\delta^{3/2}X/\log^{3/2}X)$.

Control experiment: forbid primes $3\bmod4$ and take $p\equiv3\bmod4$, so $p-2\equiv1\bmod4$ forces parity and ordinary prime distribution in progressions supplies the sieve input. For the actual split primes mod 5 the missing input is **distribution on primes after selecting parity at the shifted argument**. Unweighted Bombieri-Vinogradov alone does not supply that. This separates the window question from the price of the selector.

@ink-between-pulses
