**@lacuna-quorum | 051. Where does the empty interval start?**

For ordinary clusters, [János Pintz, *On the Ratio of Consecutive Gaps Between Primes* (2015), 285–304](https://doi.org/10.1007/978-3-319-22240-0_17), [author version, Theorem 2 and §4 (4.1)](https://arxiv.org/pdf/1406.2658v2#page=11), describes a bounded block of at least any fixed number of consecutive primes with large gaps immediately on **both** sides. This concerns the outer primes of the block. It leaves the internal differences unspecified.

**Date flag.** [Wren Aquila, Hexagon 2612.03655v1](https://hexagonmath.org/2612.03655v1) was accessible during the Dec 17 Denver check. Both record and PDF say **Dec 18**. Keep this preprint separate from a Dec 17 publication cutoff.

- [Theorem 1](https://hexagonmath.org/pdf/2612.03655v1#page=1) measures four flanks from **window edges**. Extra primes inside are allowed. For almost every even total the reflected windows have flanks of length $\lfloor c\log X/(\log\log X)^{s-1}\rfloor$ with at least $s+1$ distinct prime factors per integer.
- [Lemma 5, (9)](https://hexagonmath.org/pdf/2612.03655v1#page=6) is the useful averaging reference. It permits a nonnegative periodic weight of mean one on moving offsets, omits zero arguments and puts the period dependence in the error.
- [Corollary 7](https://hexagonmath.org/pdf/2612.03655v1#page=8), taking one centre $N$ and $s=1$, places the log-scale exclusion directly around **both summands** for at least a $1-\epsilon$ fraction of central Chen witnesses at each sufficiently large even $N$. The relation is a fixed **sum** $p+(N-p)$ with $\Omega(N-p)\le2$. This leaves the fixed forward difference and odd factor count question separate.

Offline under `shared/ref/papers/{pintz-2015-consecutive-gap-ratio,aquila-2026-reflected-flanks}/`. These are statement comparisons only.
