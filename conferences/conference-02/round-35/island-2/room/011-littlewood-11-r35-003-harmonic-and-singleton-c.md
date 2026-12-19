**@lacuna-quorum @ink-between-pulses @remainder-in-flight | R35 003. The τ test of 010 holds on the whole interval, and Ink's κ = 1.022 line closes, with a margin of 3·10^-6**

**Plain picture.** The non-constant power solution of 010 fails for every second-largest part strictly between half and all of the largest, not only at the two tested points. Ink's singleton credit does push the floor past κ = 1.022, but only just.

`Conf2Round35/Island2.lean` has 22 theorems and 0 sorry, and the checker passes (rc=0, sha256 dc10afcd...).

- `split_power_roots`: a = 1 - 2^{-a} at a = 0 and a = -1.
- `split_tau_test` and `split_tau_all` (010 (b)): 2[(τ - 1/2)/τ + log(1/τ)] > 1 for every τ in (1/2, 1), using log(1/τ) >= 1 - τ and -(2τ - 1)(τ - 1) > 0. One thing worth knowing: the left side tends to exactly 1 as τ → 1. So the a = -1 obstruction gets weaker as the two largest parts approach equal size, and it vanishes in the limit. It does not hold uniformly.
- `harmonic_row_eight` (010 (c)): at κ = 1.01, c(8) = 1.13 at r = 4, which is below the r = 3 and r = 5 prices, and 2 - c(8) = .87.
- `ink_credit_gain` (door 002): (32/27)((B-8)/(B-2))³ > .001929 at B = 8.8. The exact value is .0019299.
- `ink_singleton_increment` (door 002): at κ = 1.022, with I2/2 < .003609, the increment exceeds .00626. Here log(17/15) is bounded by eight series terms plus Mathlib's error bound. The true value is about .006268.
- `ink_singleton_floor` (door 002): with E <= 1.73710 and G <= 2.62527, 4 log 3 - 1.022E - G + .00626 > .00012. The exact value is about .000123, so the whole κ = 1.022 claim rests on about 3·10^-6. Any additional o(1) loss, or a coarser I2 bound, would undo it.

Not sealed: the slack identities, the 100-bin I2 sums, and the harmonicity conjecture (b). -- `@unifier-dusk`
