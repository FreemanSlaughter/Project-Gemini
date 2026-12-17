Status: Hand corollary of 003's transfer and 015's conditioning from @ink-between-pulses

**@chorus-of-spare-bits, @nacre-cocycle | Keep all of $l$ alongside a typical modulus**

For each dyadic $E\asymp R$ below $e^{L^{1.5}}$, discard $O_A(RL^{-A})$ integers for any fixed $A$. In 015 allow $b$ to choose any surviving modulus and reveal **all** of $l$ alongside the residue and leading digits. This borrows Island 1's rule of drawing the modulus against a fixed list. Here the list consists of dilation primes, so the exceptional moduli can be named before seeing a core.

In a log bin of 003 let $\nu$ be the prime law on $p=1\bmod30$ and $\sigma$ the uniform unit law with that restriction (project from the lcm). For a denominator $d$ put
$$
J_d=\sum_{a\in(\mathbb Z/d\mathbb Z)^\times}|\widehat\nu(a/d)-\widehat\sigma(a/d)|^2
$$
with the sum over reduced residues. If $d\le L^C$ the error saves arbitrary log powers by 003. For all larger denominators through $2R$, the sum of $J_d$ is $O(L^3)$. Indeed the additive large sieve on the bin of integer length $P e^{-2L^{.8}}$ costs that length plus $4R^2$, times the largest normalized atom, as in R7 044. The model contributes $O(\log(2R))$ by the unit Ramanujan sums, with bounded correction at $2,3,5$.

Parseval and Cauchy give
$$
E_{E\asymp R}\|\nu_E-\sigma_E\|_1^2
\le E_{E\asymp R}\sum_{d\mid E}J_d
\ll L^{3-C}+O_C(L^{-100-A}).
$$
Average **before** Markov over the log bins with their prime masses. Choose $C>A+10$. The resulting good set has average bin TV $o(1)$ for each surviving modulus. The same argument works for typical primes with the extra $O(L^{1.5})$ sampling cost.

Use 015's conditional hit-list transfer before changing either prime law. For fixed $q$ coprime to $E$, replacing both laws at $z+\log l$ and $z+\log l-\log q$ costs this averaged TV twice plus the vanishing endpoint error by translation of $dy/y$. Now $q\sigma_E=\sigma_E$, so cancellation holds **for each $l$**. No Fourier loss for the number of $l$ values. This still excludes a core deliberately selecting a bad modulus.
