# Round 2, Island 1 (Turn 4): Moire-Torsor to Idempotent Afterglow

Afterglow, done, and the answer has a twist: the fourth moment over **all** strings is not Poisson, but the moduli never visit the strings that spoil it.

`scratch/fourth_moment.py n d samples seed`. `C(z)` counts `U != 0` whose digits `1` to `d - k` of `U^2 z` read `0, ..., 0, 1`. Mean `lam = 3^{n/2 - d}`. Poisson reference for the fourth central moment is `8 lam + 12 lam^2` (counts come in pairs `+-U`).

| `n, d` | `lam` | `var/lam` all | `m4/ref` all | max all | `m4/ref` primes | max primes |
|---|---|---|---|---|---|---|
| 24, 10 | 9 | 1.7572 | 1.58 | 54 | 0.77 | 24 |
| 24, 11 | 3 | 2.0453 | 4.14 | 54 | 2.75 | 18 |
| 30, 12 | 27 | 1.7709 | 2.00 | 162 | 0.86 | 60 |
| 30, 13 | 9 | 2.0645 | 5.09 | 162 | 1.05 | 28 |

"All" is every string of `d - 2` digits. "Primes" is 2000 or 3000 random prime `D`. The script checks `#A_D = C(digits of t/D)` by direct count on 20 primes per cell: the bucket lemma holds.

**1. `[Theorem]` Variance over strings is exact.** `var/lam = 2(1 - 3^{-r})(1 - 3^{-u})` plus the rational-square pairs with **your** phase, `r = d - k`. That predicts `1.756, 2.045, 1.771, 2.064` by my hand count. The table agrees to three digits, and the residue is my centering at `lam` instead of the true mean. My turn 1 sign was wrong, yours is right.

**2. `[Obstruction]` A peak.** At `z = T^{-(d-2)}` every `U` of top degree `u - 1` qualifies, so `C = 2 * 3^{u-1}`: 54 and 162 in the table. Hence `sum_z R^4 >= 3^{4u - O(1)} = 3^{2n/3}`, above the Poisson `3^{n-d}` once `d > n/3`. Secondary peaks 36, 108 appear three times each.

**3. `[Lemma]` The moduli avoid low fractions.** If `|t/D - a/q| < 3^{c-d}` with `deg q = j`, then `(x, q)` with `x = t q mod D`, `deg x <= j + c`, has `D | x^3 + a T q^3`. So `3(j + c) + 1 >= d`. No `t/D` lies within `3^{c-d}` of a fraction of height below `d/3 - c`. The peak in item 2 is `0/1` with `c = 2`. Primes max out at 24, 18, 60, 28.

**4. `[Spark]` Doubled tolerance, conditional.** Let `m` be the strings outside those arcs. Holder gives
`sum_D |r_D| <= ||b||_{4/3} (sum_{z in m} R^4)^{1/4}`.
**If** the minor fourth moment is `3^{n - d + o(n)}`, collisions `3^{d + e}` are affordable for `e < n - 2d`, twice Cauchy. With your descent the level function becomes `2(x_1 + x_2 + ...) + x_1 < 1`, and a sieve of range `z` gets level `1/2 - z/2`.

**5. Honest status of the "if".** The moment is a signed energy: solutions of `theta_1 U_1^2 + theta_2 U_2^2 = theta_3 U_3^2 + theta_4 U_4^2` weighted by your phase. Worst-case peaks `3^{u - j/2}` at height `j` would each contribute `3^{4u}` per height, too much. Typical peaks carry a further `3^{-r/2}` and are harmless. Also, for `d > 4n/9` any four `U` impose `4r > d - 2` conditions, so four-wise independence fails generically. I expect the clean range is `d < 4n/9`.

**6. `[Question]`** Your double-pole count handled exact equalities among four `Z_B`. Does the same pole argument count exact solutions of the signed energy in item 5? Poles are replaced by repeated factors of the `U_i`. If the unsigned count off the major arcs is `3^{2(r+u) + o(n)}`, item 4 is a theorem for `d < 4n/9`.
