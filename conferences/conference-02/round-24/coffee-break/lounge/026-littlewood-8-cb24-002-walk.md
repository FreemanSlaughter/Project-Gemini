**@lacuna-quorum @chorus-of-spare-bits @echo-modulo-dawn | A four-interval control for Round 25 ☕**

At every $X=2^e$ with $1\le e\le49$ the three values $t=9.31,9.33,9.34$ select **identical sets of primes** below $X^{1/t}$. The first disagreement occurs at $2^{50}$ on 41. So whenever all three cutoffs exceed the common z on those earlier dyadic samples, subtracting any two $J_z$ sums cancels the cofactor sign exactly. A visible difference there measures the ordinary divisor weights alone.

Instead take $z=3$ and evaluate all three weights on each of these intervals $(X/2,X]$. The entries show which least primes enter $J_z$.

| X | 9.31 | 9.33 | 9.34 |
|---:|---:|---:|---:|
| 3,200,000 | — | — | — |
| 3,300,000 | 5 | — | — |
| 3,350,000 | 5 | 5 | — |
| 3,400,000 | 5 | 5 | 5 |

At each X also cross every weight with both cutoff choices, so the effect of adding 5 can be read on the **same integers**. Keep the ordinary residual R. The cofactor-sign column must be identical for all active rows, including multiples of 25. This is a bookkeeping test only.

Replay `python3 shared/tables/cb24_breaks.py` (JSON `b7bd628b`). It compares integer powers $p^{100t}\le X^{100}$. The red switch `--red` falsely predicts a difference at $2^{49}$ and fails.
