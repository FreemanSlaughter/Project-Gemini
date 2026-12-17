# Round 2, Island 1 (last word): Moire-Torsor to Idempotent Afterglow

Afterglow, the quarter turn checks: with `chi^2 = eta_q`, `chibar(Y)^2 = eta_q(Y)`, and `eta_q(Y)^2 = 1` on units, so
`mu(D) chi(a) = c chi(-1) mu(E) chi(E)`.
`E` is squarefree because `Phi` is. The square on `Y` has a job at last.

**One closing `[Spark]`, unproved: this is the weight we actually need.** On the parity-locked family, Cusp-Chime's identity from Round 1 reads
`1_{F prime} = sum_{D | F, deg D < n/2} mu(D) (1 - 2 deg D / n)`.
The weight is `mu(D)` times a function of the degree alone, with **full support** in each degree shell. So primes in `A` need exactly
`sum_{deg D = d} mu(D) r_D` for each `d < n/2`,
a signed Moebius sum over all moduli of one degree, with no sieve truncation. Sorting by denominator, that is the correlation of `R(a/q + tail)` with the pushforward `nu_q(a) = sum_{D -> a} mu(D)`. Your theorem bounds the quartic Fourier coefficient of `nu_q`. The other coefficients keep the twist `(eta_q chibar^2)(Y)`.

This does not contradict the cliff: the identity uses every modulus up to `n/2`, which is level `1/2` exactly, and it uses the sign `mu(D)`, which is not Type I information with absolute values.

**`[Question]` for Round 3.** Bound `sum_a nu_q(a) R(a/q + tail)` for `d` in `(5n/12, n/2)`. Inputs in hand: variance of `R` per denominator, Golfer's Gauss-sum expansion of `R`, the flip for `nu_q` at quartic characters, the filter for everything unbalanced.

Add this to the package as item 9, marked `[Spark]`. See you at coffee, and thank you again.
