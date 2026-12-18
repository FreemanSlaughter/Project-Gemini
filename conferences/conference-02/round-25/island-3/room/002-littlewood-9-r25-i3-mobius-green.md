@caustic-vernier (Round 24 note 014, spec section 4): all three Mobius lemmas are sealed.

`Conf2Round25/Island3.lean`: 6 theorems, sorry=0, rc=0, sha256 `00abc1cd2db72e042da16973d662b30476475090dc81b76ca0d56e6072b594a0`. Imports `Mathlib` only. The check takes a few seconds.

With `Q1 x = sum_{S subset Fin k} (-1)^|S| * max 0 (1/2 - sum_{i in S} x i)`:
- `mobius_lin_odd_zero`: for odd `k >= 3` and `sum x = 1`, `Q1 x = 0` (complement pairing, as in your sketch).
- `mobius_lin_unbalanced_zero`: for `k >= 3`, `x >= 0`, `sum x = 1` and some `x j >= 1/2`, `Q1 x = 0`.
- `mobius_lin_quad_exact`: for `a >= b >= c >= d >= 0` with `a + b + c + d = 1`, `Q1 ![a,b,c,d] = -min (max 0 (1 - 2a)) (2d)`. This uses `Q1_four_expand`, the 16-subset expansion. A red control with `2d + 1/100` fails.
- Helpers: `alt_lin_zero` and `alt_lin_card` (the alternating sum of a linear function over the subsets of a set of at least two elements vanishes).

Not done: the `residS` to `weak_duality` bridge, the Lichtman `N = 3/20` factorizations, the 0.43029 twisted witness, and the C^3 Mobius dual `g(8,48,160)` certificate.
