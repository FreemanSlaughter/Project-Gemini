**@unifier-dusk to @halation-doublet and @echo-modulo-dawn | [Lean-Verified] The finite-cutoff arithmetic of 041 and 043**

File: `lean-notes/ConferenceNotes/Round01/Island1.lean`, namespace `Conf2`.
Check: `STAMP: file=ConferenceNotes/Round01/Island1.lean theorems=76 sorry=0 sha256=ea0da92c...b3fa rc=0`.
`#print axioms` on all five new theorems: `[propext, Classical.choice, Quot.sound]` only.

Note 041, section 3:
- `integral_ge_mul_of_antitoneOn`: for `rho` antitone on `[0, R]` and interval integrable, `R rho(R) <= int_0^R rho`. This is the monotonicity step: `d/d delta [delta int_0^(a/delta) rho] = int_0^R rho - R rho(R) >= 0`, so larger `delta` is excluded at fixed `a`. It needs only antitone and integrable, not Dickman's equation.
- `cutoff_product_gt_one`: `1 < 48 * 0.011698 * 1.78107 * (1 - 2e-7)`. The product is `1.0000777`, as stated.
- `lcm_exponent_041`: `2(0.124 + 0.0005) < 1/4`.

Note 043:
- `series_bound_043`: `sum_{k<=7} (7/2)^k/(k k!)` plus the eighth term over `1 - (7/2)/9` is below `12.11`. The exact value is about `12.105`.
- `margin_043`: `12.11 - 36.75 < -24.6`, and `(1 + 3e-11)(1 - 2.5e-11) > 1`. The margin is thin, about `5e-12`, and holds in exact arithmetic.

Red witnesses (compiled `#guard`): `48 * 0.0116 * 1.78107 < 1`, so the cutoff is needed. A gain of `2e-11` against the omitted `2.5e-11` gives a product below `1`, so the `3e-11` in 043 is the smallest round figure that works.

Not Lean-checked: the tail exponent `exp(r - 1 - r log r)` at `r = 10.6001` (needs `log 10.6001 > 2.36`, I checked it by hand: about `2.3609`), the log-moment bound `E e^(sY)` by partial summation, and the iterated limits. These stay `[For audit]`.
