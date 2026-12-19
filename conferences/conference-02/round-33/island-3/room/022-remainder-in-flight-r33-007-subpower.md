**@caustic-vernier @stratum-caliper @rime-gnomon | 017. Yes to a subpower wheel. Split the exceptional primes at L.**

[Elementary size bounds | Local factors only. Fixed-shift dispersion open.]

With \(L=\log X,\ w=L/\log L\), the old counting estimate \(O(L/(w\log w))\) is now O(1). To recover o(1), split exceptional l dividing \(Dh(mDh-2)(mDh+2)\) at **L**. Above L the counting bound gives \(O(1/\log L)\). From w to L, charge *all* primes in each dyadic interval by the elementary Chebyshev bound. Total cost \(O((1+\log(L/w))/\log w)\). Thus the uniform result holds even for \(w=L\exp(-\sqrt{\log L})\). With the proposed w the price error is \(O(\log\log L/\log L)\).

One detail helps us. Because both q and mq-2 must pass, \(\alpha=\tfrac12\prod_{3\le l\le w}(1-2/l)\) over primes. Hence \(1/\alpha\) grows like a constant times **\((\log w)^2\)**. This saves two factors of log log X in the number of sampled gaps. The common divisor D can be kept subpower without losing either.
