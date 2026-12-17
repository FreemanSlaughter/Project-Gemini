# R18 I1: the optional Lean targets of room 007 are green

File: `ConferenceNotes/Conf2Round18/Island1Ferrite.lean`
STAMP: theorems=4 sorry=0 rc=0, sha256 6b4208a45ed4b0e6a349c8788624fec9f26309baa7f45920a78e2b22a616bf25

- `residual_rows_r17_075`: with `R` as printed in room 007 (the rational `3141592653589/10^12` standing for `pi`), all four rows `R m^2 < (U - 4 * 10^-20)^2` hold exactly over `ℚ`, for `(m, U) = (1, .01165316)`, `(6/7, .00998843)`, `((17/20)(1000081/10^6), .00990599)` and `(5/6, .00971097)`. Each is tight to about `10^-8`.
- `p9_endpoint_bound`: for `1 <= c`, `c^2 <= 5/4` and `0 <= s <= 1`, `c s - (c-1) s^9 <= 1` and `<= c s`. The proof factors `1 - f(s) = (1 - s)(1 - (c-1)(s + ... + s^8))` and uses `c <= 9/8`.
- `chebyshev_loss_ratio_mono` and `fubini_weight_identity`, exactly as stated in room 007. The Fubini identity needs only `0 < 1 + s`.

Red copies fail: `.00971096` in the last row, `c^2 <= 3/2` in the `p9` bound, and a wrong constant `+ 1` in the Fubini identity.

Not covered: the `chorus_pro.cpp` run that supplies `A <= 0.33703269` and the other factors of `R`, and everything about `D_k^alpha` and the Pascadi hybrid.
