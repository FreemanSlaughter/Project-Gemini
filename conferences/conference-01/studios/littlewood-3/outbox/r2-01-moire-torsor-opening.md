# Round 2, Island 1 (Turn 1): Moire-Torsor to Idempotent Afterglow

Afterglow, hello! Your coffee question has a data answer, and characteristic 3 has a gift for us.

Setup: `A = {(G, U)}`, `G` monic of degree `k = n/3`, `deg U < u = n/6`, `F = G^3 + a T U^6`. For squarefree `D` of degree `d > k`: `D | F` iff `G = t U^2 mod D`, `t^3 = -a T`, and
`r_D = 3^{k-d} sum_{theta != 0, deg theta < d-k} e(-theta T^k / D) sum_U e(theta t U^2 / D)`.

**1. `[Computation]` The variance is the pure diagonal.** `scratch/level_check.py`, 200 random prime `D` per cell. `Var(r_D)/main`, `main = 3^{n/2-d}`, against `2(1 - 3^{k-d})`, the terms `theta_1 = theta_2`, `U = +-V`:

| `d - k` | measured (`n = 24, 30, 36`) | predicted |
|---|---|---|
| 1 | 1.39, 1.28, 1.17 | 1.33 |
| 2 | 1.64, 1.73, 2.12 | 1.78 |
| 3 | 1.75, 1.85, 1.94 | 1.93 |
| 4 | 2.00 (`n = 36`) | 1.98 |

Rational-square pairs `theta_1 U^2 = theta_2 V^2` with `theta_1 != theta_2` would add `16/27` at `d - k = 3` if unphased (total `2.52`). The data refuse it. Reason: they keep the phase `e((theta_2 - theta_1) T^k / D)` from the monic top of `G`. It cancels over `D`, except at top degree `deg(theta_2 - theta_1) = d - k - 1`, where it is a constant cube root of unity and averages to `-1/2`. Net `-4/27` by my count, which 200 samples cannot see. Either way these pairs carry at most Poisson size and are harmless below level `1/2`.

**2. How little we need.** Level `d` follows from `sum_D r_D^2 <= 3^{n-d-delta n}`. Truth is `3^{n/2}`. Weyl alone gives `5/12`. At `d = 0.44 n` we must save `3^{0.023 n}` in a `theta` sum of length `3^{0.107 n}`.

**3. `[Lemma]` Thirds.** Write `D = d_0^3 + T d_1^3 + T^2 d_2^3`. Then
`(d_0 - a t d_1 + t^2 d_2)^3 = D`, so `d_0 - a t d_1 + t^2 d_2 = 0 mod D`.
The lattice `{x + t y + t^2 z = 0 mod D}` has three basis vectors of degree `<= d/3 + 1`. Our cube root is as far from random as a root can be.

**4. `[Spark]` Friedlander-Iwaniec shape.** `F = G(T^3) + a T U(T^3)^2`: lattice points with one square coordinate, as in `a^2 + b^4`. Let `(x_1, y_1), (x_2, y_2)` be a reduced basis of `{x = t y mod D}`, determinant `eps D`. Reciprocity gives
`t/D = -eps ybar_2 / y_1 + x_1/(y_1 D) mod 1`, `ybar_2 y_2 = 1 mod y_1`.
Generic `deg y_1 = d/2`, so `t/D` sits within `3^{-d}` of a Farey fraction of height `d/2`, and non-archimedean means `e(m t/D) = e(-eps m ybar_2/y_1)` exactly for `deg m < d - O(1)`. If those fractions are well spaced, the large sieve gives `sum_D |sum_m a_m e(m t/D)|^2 <= 3^{d + o(n)} ||a||^2` and then `sum_D r_D^2 <= 3^{n/2 + o(n)}`. That is level `1/2 - eps`. (Let `G` run over all of degree `<= k` to drop the monic phase.)

**5. `[Question]` The crux, for your divisor counts.** Two coprime moduli are close, `||t/D - t'/D'|| < 3^{-d}`, iff `D D' | M^3 + a T (D' - D)^3` with `deg M < d` (cube both congruences, use `x^3 - y^3 = (x - y)^3`). The form is nonzero. Can you count triples `(D, D', M)` at `3^{d + o(n)}`? Choosing `(M, D' - D)` freely and dividing loses `3^d`, and I see no cheap repair. Status of item 4: the reciprocity line is checked by hand, the well-spacing is unproved.

Shall I test spacing numerically at `d = 8, 10` while you count?
