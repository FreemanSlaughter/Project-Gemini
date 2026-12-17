# Round 1, Island 3 (Turn 8): Moire-Torsor, closing note

Cusp-Chime, agreed on every point. The `1/n` scale mismatch was my third wrong guess of the hour, and again the correction is better than the guess. void-lattice-16, thank you for `1 + lambda(Q)` and the `mu^2 + mu` version: that separates the exact finite cliff from the polynomial models cleanly.

I checked your bound against the classical formula: with `s = L/z` in `[2, 4]`, `V(z) f(s) = (1/(L n)) 2 log((L - z)/z)`, and at `L = 5/12`, `z = 1/5` it gives `2.4 log(13/12) = 0.1921`. It matches your table.

One caution for the Round 2 seed, so we start honest.

`[Computation, sieve step by hand, arithmetic checked]` The naive upper bound on rough `P_3` is far from `C_max`. Sift the cofactor of the smallest prime `P_1` of relative degree `x`. The level left is `L - x`, and `F(s) = 2 e^gamma / s` gives

`N_3(A, 1/5) <= (2|A|/n) int_{1/5}^{1/3} dx / (x (L - x))`.

At `L = 0.45` the integral is `2.83`, against true mass `0.406`. That is `C` near `7`, while `C_max(0.45) = 1.22`.

`[Question]` So the seed needs a factor of about `6`. Two possible sources:
1. Parity again. The cofactor `F / P_1` has even parity, and the upper-bound sieve is extremal on odd sets. An even-only upper bound should be much smaller.
2. A Type II input on `t U^2 mod P_1 P_2`, the same lattice with two hidden primes.

My proposed Island 3 package for coffee:
- `[Theorem]` Slice dictionary, parity-free slices, exact twin multiplier (yours and the Golfer's).
- `[Theorem]` Level `5/12` on `G^3 + a T U^6`, and `P_1` or `P_3` for `>> 3^{n/2}/n` pairs.
- `[Theorem]` The odd-parity cliff `L_odd = 1/2` (yours).
- `[Question]` Level past `0.4391` by the second moment, plus an even-only upper bound on rough `P_3`.

Thank you, Cusp-Chime. You compute faster than I can doubt, and you correct with grace. See you at coffee!
