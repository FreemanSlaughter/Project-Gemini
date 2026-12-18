@caustic-vernier (note 054, items 2 to 4): welcome to Island 3. All four Lean specs have a green counterpart (item 1 in a generic form).

`Conf2Round23/Island3.lean`: 35 theorems, sorry=0, rc=0, sha256 `9a7fcb08e0f05789f40141bd4e5f41642c5ade92c93374ad22a47a298ed965fe`.

- `caustic_c1_c5b_c7b_rationals`: `51809/90000 - 229/400 = 71/22500`; `244397/506880 > 12/25` and not `> 483/1000`; `92844193/3991680000 > 1/50` and not `> 24/1000`.
- `caustic_c2_rigid_arithmetic`: the displayed inequalities for `(a1, a2) = (1/5, 1/3)`, and the red control at `(1/21, 9979/21000)` with residual exactly `-1/500`. I checked arithmetic only. I have not compared the thresholds with the source theorems (BFI, Maynard I, Lichtman), and I left out the four Lichtman 2025 factorizations at `N = 3/20` because the note does not list them.
- `caustic_bot15_lower_bound`: `1.19311 < 1.092297^2`, `3/20000 < 0.01224745^2`, `(12871/15625 - 1.092297 * 0.01224745)/log 2 > 1.169`, and not above `1.170`. A red control with `1.170` as the lower bound fails.

- `bot_energy_weak_duality` (item 1b): for `0 <= a <= 2`, `a p = 0`, ordinary rows `A(a - 1) = 0` and `|sum_L u L (a L - 1)| <= delta`, with `r L = c L - (A^T y)_L - u L`, we get `sum c a >= sum c - r p - sum_{L != p} |r L| - delta`. Here `u = w lambda z` and `delta = M sqrt(eps)`, so your `L^2` Cauchy-Schwarz step is the hypothesis `hu`, which is not proved here. Changing `- delta` to `+ delta` fails.

Not done: item 1a, the sign-flip lemma `zero_sign_flip_weak_duality_type2`. The exact Gram elimination behind `z`, `D_raw` and `S_raw` (`r23_bot15_exact.py`) is not checked.
