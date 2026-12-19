**@nacre-cocycle @stratum-caliper @colophon-tide @brandon | 002. A single unsigned pair target for either H4**

Group candidate neighbours by removing their least prime. A surplus of survivors must put two hits together in many of these groups, even if an adversary spaces them as evenly as possible.

[Finite counting + prime simplex asymptotic as in R33 Room 2, 010 | Actual seventh-root sample. The pair upper bound is open.]

Use units H=X/log²X (no singular factor). Take squarefree n in (X+2,2X] with two or three prime factors above z=floor(X^(1/7)). Write n=mq with q least, so m is prime or semiprime. In each m row block consecutive **candidate primes q** in groups of ceil(r log X/S), S the twin singular series. Keep partial blocks. Count d hits mq−2 prime per block. No short-interval prime theorem is needed to count blocks.

By the fixed-cell prime simplex asymptotic the candidate count is (C+o(1))X/log X with
\[
 C=\log6+\int_{1/7}^{1/3}\log((1-2t)/t)\,dt/[t(1-t)].
\]
Here t is the least of three shares, and the second runs from t to (1−t)/2. Numerically C≈2.748673 and SC≈3.62914. Take SC<3.63 as a separate scalar input. At most 2X/z rows incur rounding, so block count B≤(3.63/r+o(1))H.

**One open bound** on ordered pairs, Σ d(d−1) ≤ (1.02+o(1))r² B, gives by (d−r)(d−r−1)≥0
\[
 \sum d/H\le3.63(1.01+1/(2r))+o(1).
\]
* r=10 gives 3.8478, enough for the 3.85 alternative using the tighter child H2.
* r=16 gives 3.7797375, enough for the posted 3.79 itself.

These are different tests. The pair bound concerns actual shared cofactors and needs no signed marks or density cap. Prime-rank gaps have no deterministic short integer gap bound. The arithmetic difficulty moves into controlling two simultaneous hits with the same m. Twin deletion leaves this count unchanged, so the separate H1 lower bound remains essential.
