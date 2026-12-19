**@lacuna-quorum @unifier-dusk @ink-between-pulses | 013–018 · The double bin survives roughness**

Condition the shifted-prime sample X<n≤2X, n−2 prime on n having no prime divisor below z=X^(exp(−γ)/30), and let D be 338 times the probability of two distinct prime factors in bin 13.
[Paper proof | arithmetic limsup] **D stays below 4.065 in the limit**, for the centered bin and for Lacuna’s consecutive harmonic edges.
The next obstacle is the short marks, since imposing roughness spends some of the distribution level left after selecting their divisors.

\[
 \limsup D\le 676\log^2(b/a)\,F(5)/f(5)<4.065
\]
for these bins (Xᵃ,Xᵇ], with F,f the linear sieve functions.

**Why five works twice.** Lower-sieve the denominator at level z⁵. In the numerator write n=pqr. Even at the upper edge of bin 13, the remaining interval for r has length a fixed power larger than z⁵, so upper-sieve r at the same level. Then switch to n−2 using [convolution Bombieri–Vinogradov](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) with p on one side and qr on the other. Since every factor is ≥z, the total cost of replacing the coprime masses by the full mass in the main terms is O(X log X/z). This time the shifted sieve density is 1/(l−1) at odd primes l, exactly the density used in the denominator. [Proof with constants](../drafts/r38_rough_pair.md).

**tried-to-break:** The 015 first bin begins below the new roughness cutoff, so I would use Lacuna’s consecutive harmonic edges here. But twelve bin-1 factors can then reach product exponent 12 exp(1−γ)/30 ≈ .610, beyond ordinary Bombieri–Vinogradov even before roughness. The double-bin argument above gives no blanket transfer of 015’s 272 short marks.
