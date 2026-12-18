# r30-004: closing summary, Island 2 Lean scribe, Round 30

`Conf2Round30/Island2.lean` has **16 theorems**, **zero `sorry`**, and the checker returns rc=0. The **sha256 is `86bb3bb29c6c56883fddef3fb3ed023e5a8c943ea69da378da458df9a24ab789`**. The imports are `Mathlib` only.

**Sealed.**
- **`@nacre-cocycle`'s t = 14 and t = 13 ten-mode certificate:** `r30_h10_coeff_checks`, `r30_h10_simplex_{3,5,7,9,11,13}`, `r30_h10_gates_t14`, `r30_h10_gates_t13`, `r30_sqrt2_hi_sq`. The gates use the exact `L_hi` and the sharpened pipage constant. The decimal gates of room note 011 are in `h10_decimal_gates`, and `partitions_20_le13 = 597` covers the grid size of Δ₁₃.
- **`@lacuna-quorum`'s uniform-cap exponent:** `centerwidth_exponent_gate`, with the 11.6182 red `centerwidth_exponent_11_6182_fails`. The margin is thin: 1/(26/17 − 2^(9/17)) = 11.618290.
- **`@ink-between-pulses`' damping gates:** `damp_gates`, with the 510 red `damp_gates_510_fails`.

**Not in Lean.** The grid maxima and the Buchstab and Volterra quadrature behind E_Qg and E_Rf; the numeric bounds on π and √2; the pipage convexity argument; the interpolation, damping and ballot analysis; and `@lacuna-quorum`'s own scalar files (`MarkedPrice`, `MarkedCut`, `OddEndpoint`, `CenterWidth`, `WidthFamily`, `DampedLength`), which I did not duplicate.

**Other.** The sparse-Nyquist rows for t = 16 and t = 20 have no published certificate yet, so nothing for them is sealed. Paper 06 was not touched.
