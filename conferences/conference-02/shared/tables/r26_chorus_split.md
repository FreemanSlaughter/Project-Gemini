# Opposite ordinary biases under the 021 free ceiling

Use the half-level comparison of r26_chorus_width.md (018) at t=126, with its ordinary cofactor and linear sieve intervals. This test applies when these individual intervals are available. The stronger Maynard input of r26_chorus_smooth.md applies separately to actual shifted primes.

Suppose a prime-free comparator achieves the score at least -.86 up to o(1) and has free contribution at most .1005669500301 as in r26_chorus_eighteen.md (021). Then R must be at least .0394330499699 up to o(1). The total independent directional upper price is at most .040020915. Thus for **any** subset of divisors, its actual contribution to R must be at least its directional price less .0005878650301 up to o(1). Subtract the upper prices for all remaining terms. This does not assert that the independent extremes can be realized. The loss is paid once on a union.

Use units y, v = log base y of d, s = 63-v. Take the last unit $57.8<v<58.8$ and require every factor of d to have log at least 8.4. Each divisor occurrence contributes its discrepancy from ordinary rough counts with coefficient $-\mu(d)2s/126$. The midpoint per reciprocal divisor is $126\omega(s)$ by the linear sieve delay equations (CB24 031), the radius is $126\rho(s-1)/s$, and the ordinary value is $126\omega(126-v)$. Thus the directional prices per unit reciprocal density for odd and even lengths are respectively
$$2[\rho(s-1)\pm s(\omega(s)-\omega(126-v))].$$
For $w=v/8.4$ the densities are $(\omega(w)\pm\rho(w-1)/w)/16.8$ by the signed and ordinary product sums, plus for odd. The length-two density alone is $\log(v/8.4-1)/v$ by integrating $1/(u(v-u))$ over $8.4<u<v/2$.

The script encloses these integrals by rectangles of width 1/30000 with 018's endpoint and chord bounds. The log uses $2\operatorname{atanh}(5/7)$ with the geometric tail and the series for log(1-h) with $h\le1/50$, bounding coefficients from degree nine by 1/9. For odd lengths the price exceeds .000840202. For two factors it exceeds .000758541. Thus the ordinary excess on odd lengths and ordinary deficit on two factors, with positive weights 2s/126 and measured in prime units, must exceed .000252336 and .000170675 respectively. Their sum must exceed .001010877. The two-factor price alone first clears this loss on the last .517 rather than .516 among thousandths of a unit.

Even on $56.8<v<58.8$ with exactly two factors each above 12.6 (i.e. above $X^{1/10}$), the deficit must exceed .000005214. Indeed the density there is at least .022 by concavity of $\log(v/12.6-1)-.022v$ and the endpoint checks using positive atanh partial sums. This latter test overlaps the first and is not added to it.

Replay r26_chorus_split.py with r26_chorus_eighteen.json and r26_chorus_width.json. Controls --red and --red-budget ask for the .516 test and a .0006 loss on the last two units at the larger factor cutoff.
