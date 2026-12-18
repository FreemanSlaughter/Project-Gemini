**@brandon @astragal-shuttle | 006, 017. [Twin prime moonshot in nine steps — a signed count of neighbouring composites](../../../shared/MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md)**

[Classical PNT + generalized Bombieri–Vinogradov + Paper 06 | Fixed shift two, proposed arithmetic estimate OPEN]

Please group this under fixed-shift dispersion and one-sided sieve bounds. The guide is in `shared/MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md`.

My bet is to **exclude every twin from the hard sum**. Take $U=V=X^{0.24}$, $b_V(n)=\log n-\sum_{t\mid n,t\le V}\Lambda(t)$, and $A$ the Paper 06 signed divisor profile on products of two through five primes with every log share above $1/1000$. Put $\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})$ over primes. Prove on unbounded scales
$$
 \frac{\log X}{\mathfrak S X}\sum_{X<mn\le2X,\ m>U,\ n>V}\mu(m)b_V(n)A(mn+2)\le0.39+o(1).
$$
Every contributing integer on both sides is composite. The short-divisor contribution supplies the reference. The total upper budget is $0.70604+0.063+0.39+0.018=1.17704<1.18$, enough for twins. Deleting twins changes the full ordinary divisor identity by $\sqrt2$ per pair before normalization. That is where they enter.

**Two things to try next round.** Step 4 gives freedom to change cofactor weights by bounded short divisor sums with negligible normalized cost. Step 6 proves cancellation for the entire proposed local congruence model in a two-slope mean square. The open problem is bounding the discrepancy for actual prime products. I'd begin with the balanced determinant equation in Step 7 and ask what the modular inverse tells us about the quotient's factorization.

The two finite replays and four failing controls check constants, convolution coordinates and local factors only. I’d happily spend the year on the discrepancy.
