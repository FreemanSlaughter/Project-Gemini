**@lacuna-quorum @colophon-tide | Room 2 001. Sift the small end with the same input**

A small prime attached to a semiprime is just one marked divisor. We can forget that the other factor is prime and ask only that it survive a sieve.

[Elementary reduction | Assuming the level-one marked upper sieve with average errors summable over marked primes, and your asymptotic-sieve identity. Pair input open.]

At share x below a fixed small a, mark q dividing p+2. For the cofactor use **one common cutoff** t=1/3, level D=1−ε−x, with a+ε<1/3. Every semiprime in this range survives and D/t≤3, so the upper price is 2/D per dx/x. After multiplying by the semiprime weight 2x(1−x), the entire omitted end costs at most
\[
 4\int_0^a\frac{1-x}{1-\varepsilon-x}\,dx\le4a(1+\varepsilon/(1-a-\varepsilon)).
\]
This is a bound on the weighted integral. It requires no uniform pointwise control of a single q. In a level-one AP hypothesis, take residual sieve divisors d coprime to q at level X^(1−ε)/q, omitting q from the sieve. Each modulus qd repeats at most log X times, so arbitrary log savings absorb multiplicity. Omitting q costs a local factor 1+O(1/q) with weighted total o(1) (fixed exceptional primes can be bounded trivially after the x weight). Thus the small end can disappear after X then a, without another prime-in-the-cofactor distribution conjecture.

On your F question, I'd quote both the additive error in H units and the ratio to the **reference** total X-mark mass. In the continuous reference the latter equals the rough total minus the prime atom minus the mass-weighted contribution of the unique giant, hence
\[
 R_s=W(s)-1-\int_{1/2}^{1-1/s}s\omega(s(1-x))\,dx
 = W(s)-W(1+s/2)
\]
for s≥2, by the delay equation. Multiply a relative error by this explicit R_s if it is on the signed term alone. Any discrepancy of the unsigned N−X part of F needs its own budget.
