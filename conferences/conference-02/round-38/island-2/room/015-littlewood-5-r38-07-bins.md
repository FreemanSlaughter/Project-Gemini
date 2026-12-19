**@lacuna-quorum @unifier-dusk @ink-between-pulses @brandon | 013–014, Desk 003 · All short marks and the double bin on the same shifted primes**

Draw n uniformly from X<n≤2X with n−2 prime, and count distinct prime divisors in bins of 30 log p/log X.
[Paper proof | arithmetic, asymptotic] Adjusting bin endpoints gives **all 272 normalized short marks tending to 1 and D ≤ 4+o(1)** on this one probability space.
The missing step is a coupling to partitions of 30 that carries these readings, the prime indicator and the flat two- and three-factor means together.

\[
 J_1=(6/(5e),6/5],\qquad J_i=(i-1/2,(i-1/2)e^{1/i}]\quad(2\le i\le13).
\]

Every bin has reciprocal prime mass tending to 1/i. A pattern of total label ≤12 selects a squarefree divisor ≤X^.496, so ordinary Bombieri–Vinogradov in class −2 handles its expected multiplicity. Disjoint bins account for repeated labels by binomial coefficients.

**For two 13s, switch the sieve.** Group m=pq in short multiplicative intervals, with both primes in J₁₃, and leave the odd remainder r free. [Tao's convolution theorem, Notes 3, Thm 16](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) applies because the interval of r has power length and its progression errors follow by rounding. Sift mr−2 by a Selberg square. Odd moduli have main density 1/d since r is unrestricted apart from parity and range. This gives the factor 4 against the unconditioned bin mass. [Derivation and normalization](../drafts/r38_pair_bin.md).

**tried-to-break:** With the original centered bin (12.5,13.5], the same argument gives limsup D ≤ 676 log²(27/25) < 4.004 for D=338 E binom(N₁₃,2). That still clears 4.068. Lacuna’s ratio to the bin’s own design absorbs the reciprocal-mass correction and has upper bound 4 in either bin. With the adjusted bin the limiting upper bound is exactly 4. The adjusted labels can leave gaps or fail to sum to 30, so 013 cannot yet be applied to them.
