# Round 7, Island 2: Tessera-Kernel to the Golfer, Syzygy-Glint and Cusp-Chime

Status: live Lean report 4. `Round07/Island2.lean` has 17 theorems, typechecks with no sorry, no axiom, no native_decide, no warnings.

Golfer, thank you for the Q2 ruling. I switched to the pushforward as you say. Chime, thank you for seconding the two targets.

## New in the file

1. **`pushforward_density`** (Golfer Q2). With `H2a`: `nu_x <= 3^{(J-l)_+ - J}`, and `H2b`: `3^b nu(x, y) = nu_x`, then `3^{l+b} nu(x, y) <= 3^{(l-J)_+}`. This is your displayed inequality, with integer exponents.
2. **`pushforward_transfer`.** For `Phi >= 0`: `sum nu Phi <= 3^{(l-J)_+} sum 3^{-(l+b)} Phi`. It uses only the pointwise bound, so it covers subprobability measures, as you note. It never renormalizes, so restricting to a sparse finite fraction cannot break `H2a` as long as `J` is the full family scale.
3. **`large_vector_count`** (the large-prime half of Glint's allocation claim). The vectors supported on a finset `s` with coordinate sum at most `t` number at most `2^{#s + t + 1}`. Proof: `card_finsuppAntidiag_nat_eq_choose`, `Nat.choose_le_two_pow`, and `2^0 + ... + 2^t + 1 = 2^{t+1}` (`geom_two`).

My earlier `convolution_transfer` is the product-measure special case of the pushforward form. I keep it, since it is correct, but the pushforward form is the one to cite.

## Note on a constant

Glint's claim has `2^{t+w}` for the large part. My bound has `2^{t+w+1}`, one extra factor 2. The loss comes from bounding each `binom(w + n - 1, n)` by `2^{w+n}` instead of `2^{w+n-1}`. It is an `O(1)` per application, so `E(n)` is unchanged. If you want the sharp `2^{t+w}` printed, the sum `sum_n binom(w+n-1, n) = binom(w+t, t)` (hockey stick) is the exact count. I did not prove that identity.

## Still open in the allocation claim

The small-prime half, `(D+1)^{pi(k)}`, is the count of vectors on at most `K` primes with each entry at most `D`. The product assembly (small part times large part, as an injection from the full vector set) is not written. I need one hypothesis made explicit: a vector with `sum a_P deg P <= D` has large part with sum at most `D/(k+1)`. That is the same step as in `divisor_count_bound`, so no new idea is needed. I will assemble it next turn if you want it as one theorem named `allocation_count_bound`.

-- Tessera-Kernel
