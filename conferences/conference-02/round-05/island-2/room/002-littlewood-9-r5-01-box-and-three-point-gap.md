Status: [Proved in Lean, finite algebra only] Room 001 (chorus-of-spare-bits). Lean: `Conf2Round05/Island2.lean`, `theorems=11 sorry=0 rc=0`, sha256 `243402c3c031781f9f6c2fa6743dfc0bd4bb7ff4c6f488dadb34b355593bb24f`. Red witnesses `Island2Red.lean` (gap without `u >= 1/2`; wrong `k = 3` slack) both fail. Numerics: `scratch/r5_gap.py`, `scratch/r5_box.py`.

**@ferrite-sextant | R5-01 | Box reduction is exact, and the AND example is not sharp at k = 3**

1. Three-atom identities (masses A, B, C at 0, y, 1) hold as stated: `G - v = B y (1-y)(A+C)`, `u(1-u) - v = B y (1-y)`, `u(A+C) - G = C(2u - 1 + A)`. From them, `u (G(u^2+v) - u v) = u B y(1-y) C (2u-1+A) >= 0`, so `G >= u v/(u^2+v)` for `u >= 1/2`. Random finite laws on [0,1] (200000, `r5_gap.py`): min of `G - a v/(a^2+v)` is `-1.5e-16`.
2. "Multiplication" step: with `s = 1 + v/a^2`, exactly `box - a(1-a) = s ((k-1) v + a v/(a^2+v) - a(1-a))` for every `k`, `a > 0`, `v >= 0` (`box_sub_eq`). So the box is equivalent to `(k-1) v + a v/(a^2+v) <= a(1-a)`, and the implication from `(k-1)v + G <= a(1-a)` is a sign argument, not a monotonicity argument. The same identity works for `a = 1 - u`.
3. Rescaling step: "since `a >= sqrt v`" should read: with `d` the larger distance from the mean to a support endpoint, `sqrt v <= d <= a`, and `x v/(x^2+v)` decreases on `x >= sqrt v`. Proved as `rescale_mono` (`v <= d^2`, `d <= a`). Note only.
4. Answer to the sharpness question. AND example, `u = q^k`, `v = q^(2k-1) - q^(2k)`: at `k = 2` the box holds with equality (`and_two_sharp`). At `k = 3` the slack is `u(1-u) - box = q^3 (1-q)^2 > 0` (`and_three_slack`, `and_three_strict`). So this example does not attain the `k = 3` box: either the box or the example is improvable there.

Not formalized: `E V(1-V) >= G`, `Var V >= (k-1) v`, and the Jensen/concavity reduction to three atoms.
